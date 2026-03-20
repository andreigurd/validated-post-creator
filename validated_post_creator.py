import requests
from tabulate import tabulate

BASE_URL = "https://jsonplaceholder.typicode.com"

def get_all_posts(user_id=1):
    # set user_id to 1 to start the artificial numbering
    """Get all posts"""
    # all posts, no user id
    url = f"{BASE_URL}/posts"
    response = requests.get(url)

    if response.status_code == 200:
        return response.json()
    else:
        print(f"Error fetching posts: {response.status_code}")
        return []

def create_post(title, body, user_id=1):
    """Create a new post"""
    # note server/ database assigns post ID. Request assings userID.
    url = f"{BASE_URL}/posts"
    data = {
        "userId": user_id,
        "title": title,
        "body": body                
    }

    response = requests.post(url, json=data)

    if response.status_code == 201:
        print(f"Created post: {title}")
        return response.json()
    else:
        print(f"Failed to create post: {response.status_code}")
        return None

def delete_post(post_id):
    """Delete a post"""
    url = f"{BASE_URL}/posts/{post_id}"

    response = requests.delete(url)

    if response.status_code == 200:
        print(f"Deleted post {post_id}")
        return True
    else:
        print(f"Failed to delete: {response.status_code}")
        return False

def display_posts(posts):
    """Display posts in a table"""
    if not posts:
        print("No posts found!")
        return

    # Prepare data for table
    table_data = []
    for post in posts:

        table_data.append([
            post['id'],            
            post['title'],
            post['body']
        ])

    headers = ["ID", "Title", "Body"]
    print("\n" + tabulate(table_data, headers=headers, tablefmt="grid"))

def edit_title(post_id, new_title):
    """Edit post title"""    

    # new_title = input(f'Enter new post title": ')    

    url = f"{BASE_URL}/posts/{post_id}"
    data = {
        "title": new_title
    }

    response = requests.patch(url, json=data)

    if response.status_code == 200:
        print(f"Updated post {post_id}.")
        return response.json()
    else:
        print(f"Failed to update: {response.status_code}")
        return None

def edit_body(post_id, new_body):
    """Edit post body"""    

    # new_body = input(f'Enter new post body text": ')    

    url = f"{BASE_URL}/posts/{post_id}"
    data = {
        "body": new_body
    }

    response = requests.patch(url, json=data)

    if response.status_code == 200:
        print(f"Updated post {post_id}.")
        return response.json()
    else:
        print(f"Failed to update: {response.status_code}")
        return None
    
def view_comments(post_id):
    """view post and comments"""

    post_url = f"{BASE_URL}/posts/{post_id}"
    # note endpoint comments wont have the post itself

    comment_url = f"{BASE_URL}/posts/{post_id}/comments"    

    post_response = requests.get(post_url)
    comment_response = requests.get(comment_url)
    
    if comment_response.status_code == 200 and post_response.status_code == 200:
        post = post_response.json()       
        comments = comment_response.json()

    else:
        print(f"Error fetching post or comments: {comment_response.status_code}")        
    
    print(f"\nPost ID: {post['id']}\nTitle: {post['title']}\nBody: {post['body']}\n")
    print("Comments:")
    for comment in comments:
        print(f"- {comment['name']} ({comment['email']}): {comment['body']}")


def main():
    """Main program loop"""
    user_id = 1

    print("API-Based Blog Post Manager\n")

    while True:
        print("\nOptions:")
        print("1. View all Posts")
        print("2. Create New Post")        
        print("3. Delete Post")        
        print("4. Edit Post Title")
        print("5. Edit Post Body Text")
        print("6. View Post With Comments")        
        print("7. Quit")

        choice = input("\nChoose an option: ")

        if choice == "1":
            posts = get_all_posts(user_id)
            display_posts(posts)

        elif choice == "2":
            while True:
                title = input("Enter Post title (use 5 to 100 characters): ")
                striped_title = title.strip()
                # note .strip() removes spaces for true character counts
                if striped_title == "":
                    print('Entry cannot be blank. Please try again.')
                elif 5 <= len(striped_title) <= 100:
                    break                    
                else:
                    print(f'Entered title is {len(striped_title)} characters. Please try again.')
                    continue
                
            while True:
                body = input("Enter Post body text (use 20 to 1000 characters): ")
                striped_body = body.strip()
                if striped_body == "":
                    print('Entry cannot be blank. Please try again.')
                elif 20 <= len(striped_body) <= 1000:
                    break                    
                else:
                    print(f'Entered body text is {len(striped_body)} characters. Please try again.')
                    continue                

            create_post(title, body, user_id)

        elif choice == "3":
            post_id = input("Enter Post ID to delete: ")
            delete_post(int(post_id))

        elif choice == "4":
            post_id = input("Enter Post ID to edit: ")
            new_title = input(f'Enter new post title": ')
            edit_title(int(post_id), new_title)
            
        elif choice == "5":
            post_id = input("Enter Post ID to edit: ")
            new_body = input(f'Enter new post body text": ')
            edit_body(int(post_id), new_body)
            
        elif choice == "6":
            post_id = input("Enter Post ID to view with comments: ")
            view_comments(int(post_id))                    
            
        elif choice == "7":
            print("Goodbye!")
            break

        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()
