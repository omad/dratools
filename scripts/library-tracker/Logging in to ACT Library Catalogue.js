const puppeteer = require('puppeteer'); // v23.0.0 or later

(async () => {
    const browser = await puppeteer.launch();
    const page = await browser.newPage();
    const timeout = 5000;
    page.setDefaultTimeout(timeout);

    {
        const targetPage = page;
        await targetPage.setViewport({
            width: 1587,
            height: 1109
        })
    }
    {
        const targetPage = page;
        await targetPage.goto('https://librarycatalogue.act.gov.au/cgi-bin/spydus.exe/MSGTRN/OPAC/HOME');
    }
    {
        const targetPage = page;
        await puppeteer.Locator.race([
            targetPage.locator('::-p-aria(Log in)'),
            targetPage.locator('#navbarLoginMenuLink1'),
            targetPage.locator('::-p-xpath(//*[@id=\\"navbarLoginMenuLink1\\"])'),
            targetPage.locator(':scope >>> #navbarLoginMenuLink1')
        ])
            .setTimeout(timeout)
            .click({
              offset: {
                x: 34.2109375,
                y: 21.25,
              },
            });
    }
    {
        const targetPage = page;
        await puppeteer.Locator.race([
            targetPage.locator('::-p-aria(Please enter your username or membership number)'),
            targetPage.locator('#user_name'),
            targetPage.locator('::-p-xpath(//*[@id=\\"user_name\\"])'),
            targetPage.locator(':scope >>> #user_name')
        ])
            .setTimeout(timeout)
            .click({
              offset: {
                x: 127,
                y: 25,
              },
            });
    }
    {
        const targetPage = page;
        await puppeteer.Locator.race([
            targetPage.locator('::-p-aria(Please enter your username or membership number)'),
            targetPage.locator('#user_name'),
            targetPage.locator('::-p-xpath(//*[@id=\\"user_name\\"])'),
            targetPage.locator(':scope >>> #user_name')
        ])
            .setTimeout(timeout)
            .fill('X2004795593');
    }
    {
        const targetPage = page;
        await puppeteer.Locator.race([
            targetPage.locator('::-p-aria(Please enter your passphrase.)'),
            targetPage.locator('#user_password'),
            targetPage.locator('::-p-xpath(//*[@id=\\"user_password\\"])'),
            targetPage.locator(':scope >>> #user_password')
        ])
            .setTimeout(timeout)
            .click({
              offset: {
                x: 162,
                y: 27,
              },
            });
    }
    {
        const targetPage = page;
        await puppeteer.Locator.race([
            targetPage.locator('::-p-aria(Please enter your passphrase.)'),
            targetPage.locator('#user_password'),
            targetPage.locator('::-p-xpath(//*[@id=\\"user_password\\"])'),
            targetPage.locator(':scope >>> #user_password')
        ])
            .setTimeout(timeout)
            .fill('INSERT PASSWORD HERE');
    }
    {
        const targetPage = page;
        const promises = [];
        const startWaitingForEvents = () => {
            promises.push(targetPage.waitForNavigation());
        }
        await puppeteer.Locator.race([
            targetPage.locator('::-p-aria(Log in[role=\\"generic\\"]) >>>> ::-p-aria([role=\\"button\\"])'),
            targetPage.locator('li.dropup > div button'),
            targetPage.locator('::-p-xpath(//*[@id=\\"frmLogin\\"]/div[2]/button)'),
            targetPage.locator(':scope >>> li.dropup > div button')
        ])
            .setTimeout(timeout)
            .on('action', () => startWaitingForEvents())
            .click({
              offset: {
                x: 162,
                y: 15,
              },
            });
        await Promise.all(promises);
    }
    {
        const targetPage = page;
        const promises = [];
        const startWaitingForEvents = () => {
            promises.push(targetPage.waitForNavigation());
        }
        await puppeteer.Locator.race([
            targetPage.locator('::-p-aria(8 Current loans) >>>> ::-p-aria([role=\\"image\\"])'),
            targetPage.locator('#tabMYACCOUNT-body svg'),
            targetPage.locator('::-p-xpath(//*[@id=\\"tabMYACCOUNT-body\\"]/div/div/div[1]/a/div[2]/svg)'),
            targetPage.locator(':scope >>> #tabMYACCOUNT-body svg')
        ])
            .setTimeout(timeout)
            .on('action', () => startWaitingForEvents())
            .click({
              offset: {
                x: 19.2265625,
                y: 7.375,
              },
            });
        await Promise.all(promises);
    }

    await browser.close();

})().catch(err => {
    console.error(err);
    process.exit(1);
});
