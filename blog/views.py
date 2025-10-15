# from datetime import date     # Not necessary

from django.shortcuts import render
from django.shortcuts import get_object_or_404
from .models import Post

# all_posts = [
#     {
#         "slug": "hike-in-the-mountains",
#     "image": "mountains.jpg",
#     "author": "Pranav",
#     "date": date(2025,8,1),
#     "title": "Mountain Hiking",
#     "excerpt": "Mountain views are unparalleled to any other views",
#     "content": """ Over a decade ago, I coincidentally landed up in Goa during the monsoon, I had no idea I would be in for such a treat. I have vivid memories of those weeks spent driving around the interiors on my bike, huddling under old banyan trees with fellow riders during a heavy downpour, spotting peacocks dancing in the lush greenery, cycling on idyllic islands, chatting with farmers in their paddy fields, and celebrating Sao Joao – the well-jumping festival!
#             A lot has changed in Goa since that monsoon many years ago. It’s no longer an off-season time to visit Goa. Most cafes and restaurants no longer remain shut during the rains. The roads are no longer deserted. The paddy fields, huggable old trees and Portuguese-era houses are quickly being replaced by traffic and ugly buildings.
#             But in little pockets – on the backwaters, the river, the ghats – the magic of Goa in the monsoon can still be a treat for any nature lover. Personally, I love sleeping to the show of lightening, thunder, and the sweet feeling of lashing tropical rain.
#         """
#     },
#     {
#         "slug": "programming-is-fun",
#         "image": "coding.jpg",
#         "author": "Pranav",
#         "date": date(2022, 3, 10),
#         "title": "Programming Is Great!",
#         "excerpt": "Did you ever spend hours searching that one error in your code? Yep - that's what happened to me yesterday...",
#         "content": """
#           Lorem ipsum dolor sit amet consectetur adipisicing elit. Officiis nobis
#           aperiam est praesentium, quos iste consequuntur omnis exercitationem quam
#           velit labore vero culpa ad mollitia? Quis architecto ipsam nemo. Odio.

#           Lorem ipsum dolor sit amet consectetur adipisicing elit. Officiis nobis
#           aperiam est praesentium, quos iste consequuntur omnis exercitationem quam
#           velit labore vero culpa ad mollitia? Quis architecto ipsam nemo. Odio.

#           Lorem ipsum dolor sit amet consectetur adipisicing elit. Officiis nobis
#           aperiam est praesentium, quos iste consequuntur omnis exercitationem quam
#           velit labore vero culpa ad mollitia? Quis architecto ipsam nemo. Odio.
#         """
#     },
#     {
#         "slug": "into-the-woods",
#         "image": "woods.jpg",
#         "author": "Pranav",
#         "date": date(2020, 8, 5),
#         "title": "Nature At Its Best",
#         "excerpt": "Nature is amazing! The amount of inspiration I get when walking in nature is incredible!",
#         "content": """
#           Lorem ipsum dolor sit amet consectetur adipisicing elit. Officiis nobis
#           aperiam est praesentium, quos iste consequuntur omnis exercitationem quam
#           velit labore vero culpa ad mollitia? Quis architecto ipsam nemo. Odio.

#           Lorem ipsum dolor sit amet consectetur adipisicing elit. Officiis nobis
#           aperiam est praesentium, quos iste consequuntur omnis exercitationem quam
#           velit labore vero culpa ad mollitia? Quis architecto ipsam nemo. Odio.

#           Lorem ipsum dolor sit amet consectetur adipisicing elit. Officiis nobis
#           aperiam est praesentium, quos iste consequuntur omnis exercitationem quam
#           velit labore vero culpa ad mollitia? Quis architecto ipsam nemo. Odio.
#         """
#     }
# ]
"""
Initially all posts were written like above, but then it was deleted because this was a static data fetching, but now the goal is to migrate those view functions to use the models and get the data from there.
"""
# Not necessary anymore
# all_posts = [

# ]

# Not necessary anymore
# def get_date(post):
#     return post["date"]

# def starting_page(request):
#     # sorted_posts = sorted(all_posts, key = get_date)
#     # latest_posts = sorted_posts[-3:]
#     # Initially above 2 lines were used for getting the latest 3 posts, 
#     # Now after importing Post model we used following line.
#     latest_posts = Post.objects.all().order_by("-date")[:3]
#     # Here -date means, descending order and :3 means top 3 posts. Thus we are getting 3 latest posts.
#     # One thing to remember django does not support negative indexing. Thus [-3:] does not work
#     return render(request, "blog/index.html", {
#         "posts": latest_posts
#     })   # The second argument is the path. django will look into templates folder and from then the path is provided.

# def posts(request):
#     all_posts = Post.objects.all().order_by("-date")    # this is the new line added after removing all_posts list above.
#     return render(request, "blog/all_posts.html", {
#         "all_posts": all_posts
#     })

# def post_detail(request, slug):     # Here the 2nd argument is a dynamic url with a name slug. We have named it in urls file in blog app.
#     # identified_post = next(post for post in all_posts if post["slug"] == slug)
#     # The above line is not needed anymore.
#     # identified_post = Post.objects.get(slug = slug)     # First slug the field defined in model post, second is the argument passed is the slug argument.
#     # The above line of identified post also works, but we will use the following line because we want to also check if there is an error, and what should be displayed for 404
#     identified_post = get_object_or_404(Post, slug = slug)
#     return render(request, "blog/post-detail.html", {
#         "post": identified_post,
#         "post_tags": identified_post.tags.all()
#     })


"""
Finally we changed to following class based views. This was done in lecture 189: Converting Views to Class Based

"""

from django.views.generic import ListView

class StartingPageView(ListView):
    template_name = "blog/index.html"
    model = Post
    ordering = ["-date"]
    context_object_name = "posts"

    def get_queryset(self):
        queryset = super().get_queryset()
        data = queryset[:3]
        return data
# After writing this class, sarting page function was deleted above.


# This following class substitutes above post_detail(request, slug) function
class AllPostsView(ListView):
    template_name = "blog/all_posts.html"
    model = Post
    ordering = ["-date"]
    context_object_name = "all_posts"


# This following class substitutes above posts(request) function
from django.views.generic import DetailView
from .forms import CommentForm

# class SinglePostView(DetailView):
#     template_name = "blog/post_detail.html"
#     model = Post

#     # The following method is added because our tags were not getting displayed because of just above class
#     def get_context_data(self, **kwargs):
#         context = super().get_context_data(**kwargs)
#         context["post_tags"] = self.object.tags.all()
#         context["comment_form"] = CommentForm()
#         return context

# Initially Detail View was used like written above but then we had to handle post requests, thus we switched to View.
from django.views import View
from django.http import HttpResponseRedirect
from django.urls import reverse

class SinglePostView(View):
    def is_stored_post(self, request, post_id):
        stored_posts = request.session.get("stored_posts")
        if stored_posts is not None:
            is_saved_for_later = post_id in stored_posts
        else:
            is_saved_for_later = False

        return is_saved_for_later

    def get(self, request, slug):
        post = Post.objects.get(slug = slug)
            
        context = {
            "post": post,
            "post_tags": post.tags.all(),
            "comment_form": CommentForm(),
            "comments": post.comments.all().order_by("-id"),
            "saved_for_later": self.is_stored_post(request, post.id),
        }
        return render(request, "blog/post_detail.html", context)

    def post(self, request, slug):
        comment_form = CommentForm(request.POST)
        post = Post.objects.get(slug = slug)

        if comment_form.is_valid():
            comment = comment_form.save(commit = False)
            comment.post = post
            comment.save()
            
            return HttpResponseRedirect(reverse("post-detail-page", args = [slug]))
        
        context = {
            "post": post,
            "post_tags": post.tags.all(),
            "comment_form": comment_form,
            "comments": post.comments.all().order_by("-id"),
            "saved_for_later": self.is_stored_post(request, post.id),
        }
        return render(request, "blog/post_detail.html", context)


class ReadLaterView(View):
    def get(self, request):
        stored_posts = request.session.get("stored_posts")

        context = {}

        if stored_posts is None or len(stored_posts) == 0:
            context["posts"] = []
            context["has_posts"] = False
        else:
            posts = Post.objects.filter(id__in = stored_posts)
            context["posts"] = posts
            context["has_posts"] = True

        return render(request, "blog/stored_posts.html", context)


    def post(self, request):
        stored_posts = request.session.get("stored_posts")

        if stored_posts is None:
            stored_posts = []

        post_id = int(request.POST["post_id"])

        if post_id not in stored_posts:
            stored_posts.append(post_id)
        else:
            stored_posts.remove(post_id)

        request.session["stored_posts"] = stored_posts

        return HttpResponseRedirect("/")
    

     