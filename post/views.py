from django.shortcuts import render, get_object_or_404, redirect
from post.models import Post
from post.forms import CommentForms, PostForms
from post.utils import login_required


def post_detail(request, id):
    post = get_object_or_404(Post, id=id)
    comments = post.comments.all()
    form = CommentForms()

    return render(request, 'accounts/detail.html', {
        'accounts': post,
        'comments': comments,
        'form': form
    })


@login_required
def add_comment(request, id):
    post = get_object_or_404(Post, id=id)
    if request.method == 'POST':
        form = CommentForms(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.post = post
            comment.user = request.user
            comment.save()
    return redirect('accounts:detail', id=id)


def post_create(request):
    if request.method == 'POST':
        form = PostForms(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('accounts:post_detail')
    else:
        form = PostForms()
    return render(request, 'post/create.html', {'form':form})





