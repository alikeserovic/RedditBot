import praw #praw is a necessary package for this bot
import login_info #config is a separate file in which I declared my login information for privacy reasons

#This will log us into our Reddit account
def login():
    reddit = praw.Reddit(
                client_id = login_info.client_id, 
                client_secret = login_info.client_secret, 
                password = login_info.password, 
                user_agent = "testing redditbot", #Put anything here
                username = login_info.username 
                )
    return reddit

#Prints information about last few posts on a subreddit
def retrieve_information(reddit):
    for post in reddit.subreddit("test").new(limit=5):
        print(post.title) #Print post title
        print(post.score) #Print post score
        print(post.id) #Print post id
        print(post.url) #Print post URL
        print(post.author) #Print post author
        print(post.author.link_karma) #Print post author's karma
        print() #Skip line

#Print information from a SPECIFIC reddit post using a url
def retrieve_specific_information(reddit):
    post = reddit.submission(url="https://www.reddit.com/r/GVSU/comments/1n71vgo/would_i_get_in_trouble_for_picking_wild_grapes/")
    print(post.title) #Print post title 
    comments_list = post.comments.list() #Make a list of all comments on a post
    for comment in comments_list:
        print(comment.author) #print the comment author
        print(comment.body) #Print what the comment said
        print() #Skip line
    
#Upvote a post that contains a keyword
def upvote_post(reddit):
    for post in reddit.subreddit("test").new(limit=5):
        if "Whatever" in post.title: #Checks if post has a keyword
            post.upvote() #Upvotes the post

#Reply to a comment
def reply_to_comment(reddit):
    for comment in reddit.subreddit("test").comments(limit=25): #Checks newest posts and checks their comments
        if "Whatever" in comment.body: #Check if comment has a keyword
            comment.reply("I love cats!") #Reply to comment

#Upvote a comment that contains a keyword
def upvote_comment(reddit):
    for comment in reddit.subreddit("test").comments(limit=25):
        if "Whatever" in comment.body: #Checks if comment has a keyword
            comment.upvote() #Upvotes the comment

#Reply to a comment with an image link
def reply_with_image(reddit):
    for comment in reddit.subreddit("test").comments(limit=25):
        if "Whatever" in comment.body: #Checks if comment has a keyword
            comment.reply("[Cat Link](https://i.imgur.com/Ve9zZPX.jpeg)") #Posts hyperlink of a cute cat


reddit = login()

#upvote_comment(reddit)