import sys
from datetime import datetime


def main():
    print(f"[{datetime.now():%Y-%m-%d %H:%M}] Starting GitHub Trends Daily Summary...")

    # Step 1: Fetch trending repos
    print("Fetching trending repositories from GitHub...")
    from github_trending import fetch_trending

    repos = fetch_trending()
    if not repos:
        print("No trending repos found. Exiting.")
        sys.exit(0)
    print(f"Found {len(repos)} trending repos.")

    # Step 2: Summarize with LLM
    print("Generating summary with LLM...")
    from summarizer import summarize

    summary_html = summarize(repos)
    print("Summary generated.")

    # Step 3: Publish to Cloudflare R2
    print("Publishing to Cloudflare R2...")
    from r2_publisher import publish

    page_url = publish(summary_html)
    print(f"Published: {page_url}")

    # Step 4: Send Bark notification
    print("Sending Bark notification...")
    from bark_notifier import notify

    date_str = datetime.now().strftime("%Y-%m-%d")
    notify(f"GitHub Trending {date_str}", page_url)
    print("Bark notification sent.")


if __name__ == "__main__":
    main()
