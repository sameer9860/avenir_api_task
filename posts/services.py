import requests

EXTERNAL_API_URL = "https://jsonplaceholder.typicode.com/posts"


def fetch_posts():
    
    try:
        response = requests.get(EXTERNAL_API_URL, timeout=10)
        response.raise_for_status()
        return response.json()
    
    except requests.RequestException as exc:
        print(f"Error fetching posts: {exc}")
        return []
    
    
    
def transform_posts(posts):
    transformed_posts = []
    
    for post in posts:
        original_body = post.get("body", "")
        
        #Count words fro the original body
      
        word_count = len(original_body.split()) 
        
        #Truncate the body if it exxceeds 100 characters
        if len(original_body) > 100:
            short_body = original_body[:97] + "..."
        else:
            short_body = original_body
            
        transformed_posts.append({
            "authorId": post["userId"],
            "title": post["title"],
            "body": short_body,
            "wordCount": word_count
        })
    
    return transformed_posts