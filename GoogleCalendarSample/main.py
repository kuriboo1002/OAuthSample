from calendar_agent import get_upcoming_events

def main():
    events = get_upcoming_events(10)
    if not events:
        print("予定は見つかりませんでした。")
        return
    print("今後の予定:")
    for event in events:
        start = event["start"].get("dateTime", event["start"].get("date"))
        print(f"{start} - {event.get('summary', '（タイトルなし）')}")

if __name__ == "__main__":
    main()
