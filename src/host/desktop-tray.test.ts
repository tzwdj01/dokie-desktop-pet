/**
 * 桌面托盘的行为契约（runtime/electron-helper/main/tray.js）。
 *
 * 三条行为必须成立：勾选来自配置、点一下写回相反的一档、退出项按运行形态决定自己退还是交给宿主。
 * 依赖全由调用方注入（含 Electron 的 Tray/Menu/nativeImage），所以这里不需要真的 Electron。
 */
import { describe, test } from 'node:test';
import assert from 'node:assert/strict';
import { createRequire } from 'node:module';

/** 托盘模块是给 Helper 用的 CJS，没有类型声明：这里按用到的形状窄化。 */
interface TrayModule {
  createTray(deps: Record<string, unknown>): {
    start(): Promise<void>;
    refresh(): Promise<void>;
    exists(): boolean;
    destroy(): void;
  };
}

/** 一条菜单项：只断言用到的字段。 */
interface MenuItem {
  label: string;
  type?: string;
  checked?: boolean;
  click?: () => void;
}

const { createTray } = createRequire(import.meta.url)('../../runtime/electron-helper/main/tray.js') as TrayModule;

/** 造一套假依赖：记录宿主请求、菜单模板与退出调用。 */
function harness(options: {
  appMode?: boolean;
  isBridge?: boolean;
  canQuit?: boolean;
  openTarget?: string;
  onCheckUpdate?: () => void;
  openAtLogin?: boolean;
  failSetLogin?: boolean;
  pets?: Array<Record<string, unknown>>;
}) {
  const requests: string[] = [];
  const bodies: string[] = [];
  const quits: string[] = [];
  const menus: MenuItem[][] = [];
  const loginWrites: boolean[] = [];
  let loginOn = options.openAtLogin === true;

  class FakeTray {
    setToolTip(): void {}
    setContextMenu(menu: unknown): void {
      menus.push((menu as { template: MenuItem[] }).template);
    }
    on(): void {}
    popUpContextMenu(): void {}
    destroy(): void {}
  }

  const deps = {
    app: {
      quit: () => quits.push('app.quit'),
      getLoginItemSettings: () => ({ openAtLogin: loginOn }),
      setLoginItemSettings: (settings: { openAtLogin: boolean }) => {
        loginWrites.push(settings.openAtLogin);
        if (options.failSetLogin) throw new Error('registry denied');
        loginOn = settings.openAtLogin;
      },
    },
    Tray: FakeTray,
    Menu: { buildFromTemplate: (template: MenuItem[]) => ({ template }) },
    nativeImage: {
      createFromPath: () => ({ isEmpty: () => false, resize: () => ({ setTemplateImage: () => {} }) }),
    },
    hostRequest: async (method: string, url: string, body?: string) => {
      requests.push(method + ' ' + url);
      if (body !== undefined) bodies.push(body);
      if (url.endsWith('/config')) {
        return { status: 200, body: JSON.stringify({ main: { pets: options.pets ?? [] } }) };
      }
      if (url.endsWith('/quit')) {
        return { status: 200, body: JSON.stringify({ canQuit: options.canQuit === true }) };
      }
      return { status: 200, body: '{}' };
    },
    callbackUrl: () => 'http://127.0.0.1:1/bridge',
    isBridge: options.isBridge ?? false,
    appMode: options.appMode ?? false,
    openTarget: options.openTarget,
    onCheckUpdate: options.onCheckUpdate,
    petRoute: '/dsh-pet-7340',
    platform: { templateImage: false, leftClickPopsMenu: false },
    helperDir: '.',
  };

  const tray = createTray(deps);
  return { tray, requests, bodies, quits, menus, loginWrites };
}

/** 取最后一次构建出来的菜单模板。 */
function lastMenu(menus: MenuItem[][]): MenuItem[] {
  const menu = menus[menus.length - 1];
  assert.ok(menu, '托盘应已构建出菜单');
  return menu;
}

describe('createTray —— 勾选与点击', () => {
  test('勾选状态来自配置：含 desktop / both 的两只被打勾', async () => {
    const { tray, menus } = harness({
      pets: [
        { label: 'a', id: 'a', display: 'both' },
        { label: 'b', id: 'b', display: 'web' },
        { label: 'c', id: 'c', display: 'desktop' },
      ],
    });
    await tray.start();
    const items = lastMenu(menus).filter((item) => item.type === 'checkbox');
    assert.deepEqual(
      items.map((item) => item.checked),
      [true, false, true],
    );
  });

  test('点一下写回相反的一档：both→web，web→both，desktop→none，none→desktop', async () => {
    const cases: ReadonlyArray<readonly [string, string]> = [
      ['both', 'web'],
      ['web', 'both'],
      ['desktop', 'none'],
      ['none', 'desktop'],
    ];
    for (const [from, to] of cases) {
      const { tray, menus, requests, bodies } = harness({ pets: [{ label: 'a', id: 'a', display: from }] });
      await tray.start();
      const item = lastMenu(menus).find((entry) => entry.type === 'checkbox');
      assert.ok(item?.click, '每只宠物都应有可点的开关项');
      item.click();
      assert.ok(requests.includes('POST /dsh-pet-7340/pet-display'), `display=${from} 时应把新值写回宿主`);
      assert.equal(
        (JSON.parse(bodies[0] ?? '{}') as { display?: string }).display,
        to,
        `display=${from} 应写成 ${to}（浏览器位保持不动）`,
      );
    }
  });
});

describe('createTray —— 退出项的分支', () => {
  test('应用模式：自己 app.quit()，不请求宿主', async () => {
    const { tray, menus, quits, requests } = harness({
      appMode: true,
      pets: [{ label: 'a', id: 'a', display: 'both' }],
    });
    await tray.start();
    const quit = lastMenu(menus).find((item) => item.label === '退出');
    assert.ok(quit?.click, '应用模式必须有退出项');
    quit.click();
    assert.deepEqual(quits, ['app.quit']);
    assert.equal(
      requests.some((request) => request.startsWith('POST') && request.endsWith('/quit')),
      false,
    );
  });

  test('bridge 且宿主允许：把退出交给宿主（自己退会被当成崩溃重启）', async () => {
    const { tray, menus, quits, requests } = harness({
      isBridge: true,
      canQuit: true,
      pets: [{ label: 'a', id: 'a', display: 'both' }],
    });
    await tray.start();
    const quit = lastMenu(menus).find((item) => item.label === '退出');
    assert.ok(quit?.click, '宿主允许时应有退出项');
    quit.click();
    assert.deepEqual(quits, [], 'bridge 下不得自己退');
    assert.ok(requests.includes('POST /dsh-pet-7340/quit'), '必须把退出请求交给宿主');
  });

  test('bridge 且宿主不允许：不出现退出项', async () => {
    const { tray, menus } = harness({
      isBridge: true,
      canQuit: false,
      pets: [{ label: 'a', id: 'a', display: 'both' }],
    });
    await tray.start();
    assert.equal(
      lastMenu(menus).some((item) => item.label === '退出'),
      false,
    );
  });
});

describe('createTray —— 重建后刷新', () => {
  test('refresh 重读配置：勾选跟着变，菜单被替换', async () => {
    const pets: Array<Record<string, unknown>> = [{ label: 'a', id: 'a', display: 'both' }];
    const { tray, menus } = harness({ pets });
    await tray.start();
    assert.equal(lastMenu(menus)[0].checked, true);
    pets[0] = { label: 'a', id: 'a', display: 'web' };
    await tray.refresh();
    assert.equal(menus.length, 2, 'refresh 应重新设置一次菜单');
    assert.equal(lastMenu(menus)[0].checked, false, '配置变了勾选要跟着变');
  });

  test('没建托盘时 refresh 什么都不做（托盘开关关掉的情况）', async () => {
    const { tray, menus } = harness({ pets: [] });
    await tray.refresh();
    assert.equal(menus.length, 0);
  });
});

describe('createTray —— 开机自启项（#427）', () => {
  const supportsAutostartPlatform = process.platform === 'win32' || process.platform === 'darwin';

  test('独立应用（appMode 且非 bridge）：win32/darwin 展示开机自启并跟随系统状态翻转', async () => {
    let checkUpdates = 0;
    const { tray, menus, loginWrites } = harness({
      appMode: true,
      isBridge: false,
      openTarget: 'standalone',
      onCheckUpdate: () => {
        checkUpdates += 1;
      },
      openAtLogin: false,
      pets: [{ label: 'a', id: 'a', display: 'both' }],
    });
    await tray.start();
    const menu = lastMenu(menus);
    const sepIdx = menu.findIndex((item) => item.type === 'separator');
    assert.ok(sepIdx > 0, '宠物项后应有一条分隔线');
    const appSection = menu.slice(sepIdx + 1).map((item) => item.label);
    const autostart = menu.find((item) => item.label === '开机自启');
    if (supportsAutostartPlatform) {
      assert.deepEqual(appSection, ['检查更新', '开机自启', '退出']);
      assert.ok(autostart?.click, '独立应用应有开机自启开关');
      assert.equal(autostart.type, 'checkbox');
      assert.equal(autostart.checked, false);
      autostart.click();
      await new Promise((r) => setTimeout(r, 10));
      assert.deepEqual(loginWrites, [true]);
      assert.equal(lastMenu(menus).find((item) => item.label === '开机自启')?.checked, true);
    } else {
      assert.equal(autostart, undefined);
      assert.deepEqual(appSection, ['检查更新', '退出']);
    }
    const updateItem = menu.find((item) => item.label === '检查更新');
    assert.ok(updateItem?.click);
    updateItem.click();
    assert.equal(checkUpdates, 1);
  });

  test('写登录项失败时保持系统回读的原值（不假装已开启）', async () => {
    const { tray, menus } = harness({
      appMode: true,
      isBridge: false,
      openAtLogin: false,
      failSetLogin: true,
      pets: [{ label: 'a', id: 'a', display: 'both' }],
    });
    await tray.start();
    const autostart = lastMenu(menus).find((item) => item.label === '开机自启');
    if (supportsAutostartPlatform) {
      assert.ok(autostart?.click);
      autostart.click();
      await new Promise((r) => setTimeout(r, 10));
      assert.equal(lastMenu(menus).find((item) => item.label === '开机自启')?.checked, false);
    } else {
      assert.equal(autostart, undefined);
    }
  });

  test('bridge 模式或非应用模式不出现开机自启', async () => {
    for (const opts of [
      { appMode: false, isBridge: false },
      { appMode: true, isBridge: true },
      { appMode: false, isBridge: true },
    ]) {
      const { tray, menus } = harness({
        ...opts,
        canQuit: true,
        pets: [{ label: 'a', id: 'a', display: 'both' }],
      });
      await tray.start();
      assert.equal(
        lastMenu(menus).some((item) => item.label === '开机自启'),
        false,
      );
    }
  });
});
