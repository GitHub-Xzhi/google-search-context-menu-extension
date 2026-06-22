const MENU_ID = 'google-search-selection';

function createMenu() {
  chrome.contextMenus.removeAll(() => {
    chrome.contextMenus.create({
      id: MENU_ID,
      title: ' Google搜索“%s”',
      contexts: ['selection']
    });
  });
}

chrome.runtime.onInstalled.addListener(() => {
  createMenu();
});

chrome.runtime.onStartup.addListener(() => {
  createMenu();
});

chrome.contextMenus.onClicked.addListener((info, tab) => {
  if (info.menuItemId !== MENU_ID || !info.selectionText) {
    return;
  }

  const url = 'https://www.google.com/search?q=' + encodeURIComponent(info.selectionText);

  chrome.tabs.create({
    url,
    index: typeof tab?.index === 'number' ? tab.index + 1 : undefined
  });
});