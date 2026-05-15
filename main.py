from pymongo import MongoClient
from bson import ObjectId   # 🔥 important

client = MongoClient("mongodb+srv://prashantkishorggu_db_user:test123@cluster13may.cfow2wp.mongodb.net/?appName=Cluster13may")

print(client)
db = client["ytmanager"]
video_collection = db["Videos"]

print(video_collection)


def add_video(name, time):
    video_collection.insert_one({"name": name, "time": time})


def list_videos():
    for video in video_collection.find():
        print(f"ID: {video['_id']}, Name: {video['name']} and Time: {video['time']}")


def update_video(video_id, new_name, new_time):
    video_collection.update_one(
        {'_id': ObjectId(video_id)},   # 🔥 important
        {"$set": {"name": new_name, "time": new_time}}
    )


def delete_video(video_id):
    video_collection.delete_one(
        {"_id": ObjectId(video_id)}   # 🔥 important
    )


def main():
    while True:
        print("\nYouTube Manager")
        print("1. List all videos")
        print("2. Add a new video")
        print("3. Update a video")
        print("4. Delete a video")
        print("5. Quit")

        choice = input("Enter your choice: ")

        if choice == "1":
            list_videos()

        elif choice == "2":
            name = input("Enter video name: ")
            time = input("Enter video time: ")
            add_video(name, time)

        elif choice == "3":
            video_id = input("Enter video ID: ")
            name = input("Enter new name: ")
            time = input("Enter new time: ")
            update_video(video_id, name, time)

        elif choice == "4":
            video_id = input("Enter video ID: ")
            delete_video(video_id)

        elif choice == "5":
            break
        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()