from django.shortcuts import render
from .models import Post
from django.shortcuts import get_object_or_404, redirect
from django.http import HttpResponseRedirect
from .forms import PostForm

# Create your views here.


def index(request):
   
    all_post = Post.objects.all()
    return render(request,'posts/index.html',{'posts':all_post})

def post(request, id):
   
    
    
    
    post_dict = get_object_or_404(Post, id = id)
    



    return render(request, "posts/post.html", {'post_dict': post_dict})
    
    

   
    


def newPost(request):
    if request.method == 'POST':
        form = PostForm(request.POST)
        
        if form.is_valid():
            form.save()
            return redirect("index")
            
    else:
            form = PostForm()   
    
    
    return render(request, "posts/NewPost.html",{'form':form})

def editPost(request,id):
    
    post = get_object_or_404(Post, id=id)
    if request.method == 'POST':
        form = PostForm(request.POST, instance=post)
        
        if form.is_valid():
            form.save()
            return redirect("post", id=post.id)
            
    else:
            form = PostForm(instance=post)   
    
    
    return render(request, "posts/editPost.html",{'form':form})
    

def deletePost(request,id):

    post = get_object_or_404(Post, id=id)
    
    if request.method == "POST":
        post.delete()
        return redirect("index")
    
    
    return redirect("index")
    

