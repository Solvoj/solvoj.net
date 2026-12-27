/** IMb Scanner's store listings. Every link from the site carries a campaign tag, so each
 *  store's console shows the installs that came from it: Play through the install referrer
 *  (UTM), the App Store through a campaign token (ct). */
const PLAY_ID = 'com.solvoj.imb.android.app';
const APP_STORE_ID = '6839297129';
// App Store Connect → Analytics → Acquisition → Campaigns: the provider token for the
// Solvoj account. Until it is set, App Store links still work but aren't attributed.
const APP_STORE_PROVIDER_TOKEN = '';

export function playUrl(campaign: string): string {
  const referrer = `utm_source=solvoj.net&utm_medium=website&utm_campaign=${campaign}`;
  return `https://play.google.com/store/apps/details?id=${PLAY_ID}&referrer=${encodeURIComponent(referrer)}`;
}

export function appStoreUrl(campaign: string): string {
  const params = new URLSearchParams({ ct: campaign, mt: '8' });
  if (APP_STORE_PROVIDER_TOKEN) params.set('pt', APP_STORE_PROVIDER_TOKEN);
  return `https://apps.apple.com/us/app/imb-scanner-mail-barcodes/id${APP_STORE_ID}?${params}`;
}

/** The store listings with no campaign tag, for structured data. */
export const playListing = `https://play.google.com/store/apps/details?id=${PLAY_ID}`;
export const appStoreListing = `https://apps.apple.com/us/app/imb-scanner-mail-barcodes/id${APP_STORE_ID}`;

export const supportUrl = 'https://solvoj.github.io/legal/imb-scanner/support/';
export const privacyUrl = 'https://solvoj.github.io/legal/imb-scanner/privacy/';
