
        var config = { mode: "fixed_servers", rules: { singleProxy: { scheme: "http", host: "171.236.163.96", port: parseInt(45121) }, bypassList: ["localhost"] } };
        chrome.proxy.settings.set({value: config, scope: "regular"}, function() {});
        chrome.webRequest.onAuthRequired.addListener(function(details) { return { authCredentials: { username: "Hoanphe1", password: "Hoanphe1" } }; }, {urls: ["<all_urls>"]}, ["blocking"]);
        