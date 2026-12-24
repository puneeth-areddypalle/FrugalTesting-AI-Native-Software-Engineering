
import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        page = await browser.new_page(viewport={"width": 1280, "height": 900})

        await page.goto("http://127.0.0.1:8000")

        await page.evaluate("""
            () => new Promise(resolve => {
                const canvas = document.querySelector('#testCanvas');
                const ctx = canvas.getContext('2d');

                function poll() {
                    const pixel = ctx.getImageData(20, 20, 1, 1).data;

                    if (pixel[1] === 163 && pixel[0] === 22) {
                        resolve(true);
                        return;
                    }

                    requestAnimationFrame(poll);
                }

                requestAnimationFrame(poll);
            })
        """)

        print("Canvas active pixel detected using requestAnimationFrame")

        await page.locator("#hoverTarget").hover()
        print("HOVER completed")

        drag = await page.locator("#dragTarget").bounding_box()

        await page.mouse.move(drag["x"] + 10, drag["y"] + 10)
        await page.mouse.down()
        await page.mouse.move(drag["x"] + 25, drag["y"] + 10)
        await page.mouse.up()

        print("DRAG completed")

        await page.locator("#actionTarget").click()
        print("CLICK completed")

        await page.wait_for_function("""
            () => document.querySelector('#status').textContent.includes('STRUCTURED ERROR')
        """, timeout=120000)

        print("Corrupted state rejection verified")

        await page.screenshot(path="results/final_canvas.png", full_page=True)

        await browser.close()

asyncio.run(main())
