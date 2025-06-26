#!/usr/bin/env python3
# /// script
# requires-python = ">=3.13"
# dependencies = [
#     "ipython",
#     "patchright",
# ]
# ///
import argparse
import asyncio
import sys
from datetime import datetime

from patchright.async_api import async_playwright

try:
    from IPython import embed

    HAS_IPYTHON = True
except ImportError:
    HAS_IPYTHON = False


class AdvancedScraper:
    def __init__(self, debug_mode=False, step_mode=False, slow_mo=0, screenshots=False):
        self.debug_mode = debug_mode
        self.step_mode = step_mode
        self.slow_mo = slow_mo if slow_mo > 0 else (1000 if step_mode else 0)
        self.screenshots = (
            screenshots or step_mode
        )  # Auto-enable screenshots in step mode
        self.screenshot_counter = 0
        self.network_logs = []

    def get_timestamp(self):
        """Get formatted timestamp for logging"""
        return datetime.now().strftime("%H:%M:%S.%f")[:-3]

    async def log(self, message, level="INFO"):
        """Enhanced logging with timestamps"""
        if self.debug_mode or self.step_mode:
            timestamp = self.get_timestamp()
            print(f"[{timestamp}] [{level}] {message}")

    async def take_screenshot(self, page, name="screenshot"):
        """Take screenshot if enabled"""
        if self.screenshots:
            self.screenshot_counter += 1
            filename = f"{name}_{self.screenshot_counter:03d}_{datetime.now().strftime('%H%M%S')}.png"
            await page.screenshot(path=filename)
            await self.log(f"Screenshot saved: {filename}")
            return filename
        return None

    async def highlight_element(self, locator, duration=2000):
        """Highlight an element temporarily"""
        if self.debug_mode or self.step_mode:
            try:
                await locator.evaluate(
                    """
                    element => {
                        const originalStyle = element.style.cssText;
                        element.style.cssText = originalStyle + '; border: 3px solid red !important; background-color: yellow !important; opacity: 0.8 !important;';
                        setTimeout(() => {
                            element.style.cssText = originalStyle;
                        }, arguments[1]);
                    }
                """,
                    duration,
                )
            except Exception as e:
                await self.log(f"Could not highlight element: {e}", "WARNING")

    def setup_network_logging(self, page):
        """Set up network request/response logging"""
        if self.debug_mode or self.step_mode:

            async def log_request(request):
                self.network_logs.append(
                    {
                        "type": "request",
                        "url": request.url,
                        "method": request.method,
                        "timestamp": datetime.now(),
                    }
                )
                await self.log(f"→ {request.method} {request.url}")

            async def log_response(response):
                self.network_logs.append(
                    {
                        "type": "response",
                        "url": response.url,
                        "status": response.status,
                        "timestamp": datetime.now(),
                    }
                )
                await self.log(f"← {response.status} {response.url}")

            page.on("request", log_request)
            page.on("response", log_response)

    async def interactive_pause(
        self, page, browser, context, message="Execution paused", locals_dict=None
    ):
        """Enhanced pause with IPython shell option"""
        if not self.step_mode:
            return

        print(f"\n{'=' * 60}")
        print(f"🔍 {message}")
        print(f"{'=' * 60}")

        # Take screenshot
        screenshot_file = await self.take_screenshot(page, "pause")

        while True:
            print("\nOptions:")
            print("  [c] Continue")
            print("  [s] Take screenshot")
            print("  [n] Show network logs")
            print("  [i] Open IPython shell (interact with page, browser, context)")
            if HAS_IPYTHON:
                print("  [h] Show available objects in shell")
            print("  [q] Quit")

            choice = input("\nEnter choice: ").lower().strip()

            if choice == "c":
                break
            elif choice == "s":
                await self.take_screenshot(page, "manual")
            elif choice == "n":
                self.show_network_logs()
            elif choice == "i" and HAS_IPYTHON:
                await self.open_ipython_shell(page, browser, context, locals_dict)
            elif choice == "h" and HAS_IPYTHON:
                self.show_shell_help()
            elif choice == "q":
                print("Quitting...")
                await browser.close()
                sys.exit(0)
            else:
                print("Invalid choice. Try again.")

    def show_network_logs(self):
        """Display recent network activity"""
        print(f"\n📡 Network Activity (last 10 requests):")
        print("-" * 80)
        recent_logs = self.network_logs[-10:] if self.network_logs else []
        for log in recent_logs:
            timestamp = log["timestamp"].strftime("%H:%M:%S")
            if log["type"] == "request":
                print(f"[{timestamp}] → {log['method']} {log['url']}")
            else:
                print(f"[{timestamp}] ← {log['status']} {log['url']}")
        if not recent_logs:
            print("No network activity recorded.")

    def show_shell_help(self):
        """Show help for IPython shell"""
        print(f"\n💡 Available objects in IPython shell:")
        print("  page     - Current Playwright page object")
        print("  browser  - Current browser instance")
        print("  context  - Current browser context")
        print("  scraper  - This scraper instance (self)")
        print("\nExample commands:")
        print("  await page.title()                    # Get page title")
        print("  await page.locator('h1').inner_text() # Get heading text")
        print("  await page.screenshot(path='test.png') # Take screenshot")
        print("  await page.goto('https://example.com') # Navigate")
        print("  page.url                              # Current URL")
        print("  exit()                                # Exit shell")

    async def open_ipython_shell(self, page, browser, context, locals_dict=None):
        """Open an IPython shell with current context"""
        if not HAS_IPYTHON:
            print("❌ IPython not available. Install with: pip install ipython")
            return

        print(f"\n🐍 Opening IPython shell...")
        print("💡 Use 'await' for async operations. Type 'exit()' to return.")
        print("-" * 60)

        # Prepare shell environment
        shell_locals = {
            "page": page,
            "browser": browser,
            "context": context,
            "scraper": self,
            "asyncio": asyncio,
            "datetime": datetime,
        }

        # Add any additional locals passed in
        if locals_dict:
            shell_locals.update(locals_dict)

        # Start IPython with async support
        try:
            embed(user_ns=shell_locals)
        except Exception as e:
            await self.log(f"IPython shell error: {e}", "ERROR")

    async def scrape_website(self, url):
        async with async_playwright() as p:
            # Configure browser
            # browser_options = {
            #     "headless": not (self.debug_mode or self.step_mode),
            #     "slow_mo": self.slow_mo,
            #     "args": ["--disable-blink-features=AutomationControlled"]
            #     if self.debug_mode
            #     else [],
            # }
            await self.log("Launching browser...")
            context = p.chromium.launch_persistent_context(
                user_data_dir="...",
                channel="chrome",
                headless=False,
                no_viewport=True,
                # do NOT add custom browser headers or user_agent
            )

            # browser = await p.chromium.launch(**browser_options)
            # context = await browser.new_context(
            #     viewport={"width": 1280, "height": 720},
            #     user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
            # )
            page = await context.new_page()

            # Setup network logging
            self.setup_network_logging(page)

            try:
                await self.log(f"Navigating to {url}")
                await page.goto(url, wait_until="networkidle")
                await self.take_screenshot(page, "page_loaded")

                await self.interactive_pause(
                    page,
                    browser,
                    context,
                    f"Page loaded: {url}",
                    locals_dict={"url": url},
                )

                # Extract title
                await self.log("Extracting page title...")
                title_locator = page.locator("title")
                await self.highlight_element(title_locator)
                title = await page.title()
                await self.log(f"Page title: {title}")

                await self.interactive_pause(
                    page,
                    browser,
                    context,
                    "Title extracted",
                    locals_dict={"title": title},
                )

                # Extract headings
                await self.log("Looking for headings...")
                headings = []
                for level in ["h1", "h2", "h3"]:
                    elements = await page.locator(level).all()
                    for elem in elements:
                        await self.highlight_element(elem, 1000)
                        text = await elem.inner_text()
                        headings.append({"level": level, "text": text.strip()})
                        await self.log(f"Found {level}: {text.strip()}")

                await self.interactive_pause(
                    page,
                    browser,
                    context,
                    f"Found {len(headings)} headings",
                    locals_dict={"headings": headings},
                )

                # Extract links
                await self.log("Extracting links...")
                link_locators = await page.locator("a[href]").all()
                links = []

                for i, link in enumerate(link_locators[:10]):  # Limit to first 10
                    await self.highlight_element(link, 500)
                    href = await link.get_attribute("href")
                    text = await link.inner_text()
                    links.append({"href": href, "text": text.strip()})
                    await self.log(f"Link {i + 1}: {text.strip()[:50]}... → {href}")

                await self.take_screenshot(page, "final_state")
                await self.interactive_pause(
                    page,
                    browser,
                    context,
                    "Scraping complete",
                    locals_dict={
                        "links": links,
                        "final_data": {
                            "title": title,
                            "headings": headings,
                            "links": links,
                        },
                    },
                )

                return {
                    "title": title,
                    "headings": headings,
                    "links": links,
                    "network_requests": len(
                        [log for log in self.network_logs if log["type"] == "request"]
                    ),
                    "screenshots_taken": self.screenshot_counter,
                }

            except Exception as e:
                await self.log(f"Error during scraping: {e}", "ERROR")
                await self.interactive_pause(
                    page,
                    browser,
                    context,
                    f"Error occurred: {e}",
                    locals_dict={"error": e},
                )
                raise
            finally:
                if not self.step_mode:
                    await browser.close()
                else:
                    await self.interactive_pause(
                        page, browser, context, "Ready to close browser"
                    )
                    await browser.close()


async def main():
    parser = argparse.ArgumentParser(
        description="Advanced Playwright Scraper with Debug Features"
    )
    parser.add_argument("url", help="URL to scrape")
    parser.add_argument(
        "--debug",
        action="store_true",
        help="Debug mode (visible browser, logging, network monitoring)",
    )
    parser.add_argument(
        "--step",
        action="store_true",
        help="Step-through mode (interactive with IPython shell option)",
    )
    parser.add_argument(
        "--slow-mo", type=int, default=0, help="Slow motion delay in milliseconds"
    )
    parser.add_argument(
        "--screenshots", action="store_true", help="Take screenshots at each step"
    )
    parser.add_argument(
        "--no-ipython-check",
        action="store_true",
        help="Skip IPython availability check",
    )

    args = parser.parse_args()

    # Check IPython availability
    if args.step and not HAS_IPYTHON and not args.no_ipython_check:
        print("⚠️  IPython not found. Install it for interactive shell support:")
        print("   pip install ipython")
        print("   Or use --no-ipython-check to continue without shell support\n")

    scraper = AdvancedScraper(
        debug_mode=args.debug,
        step_mode=args.step,
        slow_mo=args.slow_mo,
        screenshots=args.screenshots,
    )

    print("🚀 Starting Advanced Playwright Scraper")
    print(f"   Debug mode: {args.debug}")
    print(f"   Step mode: {args.step}")
    print(f"   Slow motion: {scraper.slow_mo}ms")
    print(f"   Screenshots: {scraper.screenshots}")
    print(f"   IPython available: {HAS_IPYTHON}")
    print("-" * 50)

    try:
        result = await scraper.scrape_website(args.url)

        print(f"\n✅ SCRAPING COMPLETED")
        print(f"📄 Title: {result['title']}")
        print(f"📝 Headings: {len(result['headings'])}")
        print(f"🔗 Links: {len(result['links'])}")
        print(f"🌐 Network requests: {result['network_requests']}")
        print(f"📸 Screenshots taken: {result['screenshots_taken']}")

    except KeyboardInterrupt:
        print("\n⚠️ Interrupted by user")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(asyncio.run(main()))
