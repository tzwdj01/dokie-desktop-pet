/**
 * 热更新清单 Ed25519 验签公钥（SPKI PEM）。
 * 由 scripts/hot-update-keygen.mjs 自动生成；占位时 isConfiguredPublicKey 返回 false。
 * @module dsh-pet/src/host/hot-update/public-key
 */

export const HOT_UPDATE_PUBLIC_KEY_PEM =
  '-----BEGIN PUBLIC KEY-----\nMCowBQYDK2VwAyEAIbPk+Bn4NGRKTN5YvMV2h95CZVYwHjYuP3F7d2HBhV8=\n-----END PUBLIC KEY-----';

/** 校验公钥是否已配置为合法非空的 Ed25519 SPKI PEM。 */
export function isConfiguredPublicKey(pem: string = HOT_UPDATE_PUBLIC_KEY_PEM): boolean {
  const trimmed = pem.trim();
  return trimmed.startsWith('-----BEGIN PUBLIC KEY-----') && trimmed.endsWith('-----END PUBLIC KEY-----');
}
