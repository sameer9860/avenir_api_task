from collections import defaultdict

from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .services import fetch_posts, transform_posts


@api_view(['GET'])
def post_list(request):
    raw_posts = fetch_posts()
    
    transformed_posts = transform_posts(raw_posts)
    
    author_id = request.query_params.get('authorId')
    
    
    if author_id is not None:
        try:
            author_id = int(author_id)
            
        except ValueError:
            return Response(
                {'error': 'authorId must be a valid integer'},
                status=status.HTTP_400_BAD_REQUEST
            )   
            
        transformed_posts = [
            post for post in transformed_posts
            if post['authorId'] == author_id
            ]     
    
    return Response(transformed_posts)


@api_view(['GET'])
def post_summary(request):
    raw_posts = fetch_posts()
    transformed_posts = transform_posts(raw_posts)
    
    author_data = defaultdict(list)

    #Group word count by author
    for post in transformed_posts:
        author_id = post['authorId']
        word_count = post['wordCount']
        
        author_data[author_id].append(word_count)
    
    summary = []
    
    #calculate Summary for each author
    
    for author_id, word_counts in author_data.items():
        total_posts = len(word_counts)
        
        average_word_count = sum(word_counts) / total_posts if total_posts > 0 else 0
        
        summary.append({
            'authorId': author_id,
            'totalPosts': total_posts,
            'averageWordCount': average_word_count
        })
    
    return Response(summary)