import os, sys, requests

GRAPH="https://graph.facebook.com/v20.0"
PAGE_ID=os.getenv("PAGE_ID","")
TOKEN=os.getenv("PAGE_ACCESS_TOKEN","")

def req(path, data):
    data=dict(data or {})
    data["access_token"]=TOKEN
    r=requests.post(f"{GRAPH}/{path}", data=data, timeout=30)
    if not r.ok:
        raise SystemExit(f"HTTP {r.status_code}: {r.text}")
    return r.json()

def post_text(message):
    return req(f"{PAGE_ID}/feed", {"message": message})

def post_link(message, link):
    return req(f"{PAGE_ID}/feed", {"message": message, "link": link})

def post_photo(message, photo_url):
    return req(f"{PAGE_ID}/photos", {"url": photo_url, "caption": message, "published": "true"})

def main():
    if not PAGE_ID or not TOKEN:
        print("Set PAGE_ID and PAGE_ACCESS_TOKEN"); sys.exit(1)
    print("1) Text post")
    print("2) Link post")
    print("3) Photo post by URL")
    choice=input("> ").strip()
    if choice=="1":
        msg=input("message: ")
        print(post_text(msg))
    elif choice=="2":
        msg=input("message: ")
        link=input("link: ")
        print(post_link(msg, link))
    elif choice=="3":
        msg=input("caption: ")
        url=input("image url: ")
        print(post_photo(msg, url))
    else:
        print("invalid")

if __name__=="__main__":
    main()
