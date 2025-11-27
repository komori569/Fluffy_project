from django.shortcuts import render, get_object_or_404, redirect

from django.views.generic import TemplateView, ListView, CreateView, DetailView, DeleteView
from django.urls import reverse_lazy
from django.utils.decorators import method_decorator
from django.contrib.auth.decorators import login_required

from .forms import FluffyPostForm
from .models import FluffyPost, Like

from django.core.mail import send_mail
from django.conf import settings


# ✅ トップページ（一覧）
class IndexView(ListView):
    model = FluffyPost
    template_name = 'index.html'
    paginate_by = 9

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        if self.request.user.is_authenticated:
            liked_post_ids = Like.objects.filter(
                user=self.request.user
            ).values_list('post_id', flat=True)
            context['liked_post_ids'] = set(liked_post_ids)
        else:
            context['liked_post_ids'] = set()

        return context


# ✅ 投稿作成
@method_decorator(login_required, name='dispatch')
class CreateFluffyView(CreateView):
    form_class = FluffyPostForm
    template_name = "post_fluffy.html"
    success_url = reverse_lazy('fluffy:post_done')

    def form_valid(self, form):
        postdata = form.save(commit=False)
        postdata.user = self.request.user
        postdata.save()
        return super().form_valid(form)


# ✅ 投稿完了ページ
class PostSuccessView(TemplateView):
    template_name = 'post_success.html'


# ✅ カテゴリ別一覧
class CategoryView(ListView):
    template_name = 'index.html'
    paginate_by = 9

    def get_queryset(self):
        category_id = self.kwargs['category']
        return FluffyPost.objects.filter(
            category=category_id
        ).order_by('-posted_at')


# ✅ ユーザー別投稿一覧
class UserView(ListView):
    template_name = 'index.html'
    paginate_by = 9

    def get_queryset(self):
        user_id = self.kwargs['user']
        return FluffyPost.objects.filter(
            user=user_id
        ).order_by('-posted_at')


# ✅ 詳細ページ
class DetailView(DetailView):
    template_name = 'detail.html'
    model = FluffyPost


# ✅ 削除
class FluffyDeleteView(DeleteView):
    model = FluffyPost
    template_name = 'fluffy_delete.html'
    success_url = reverse_lazy('fluffy:mypage')


# ✅ マイページ
class MypageView(ListView):
    template_name = 'mypage.html'
    paginate_by = 9

    def get_queryset(self):
        return FluffyPost.objects.filter(
            user=self.request.user
        ).order_by('-posted_at')


# ✅ いいね切り替え
@login_required
def like_toggle(request, pk):
    post = get_object_or_404(FluffyPost, pk=pk)

    like, created = Like.objects.get_or_create(
        post=post,
        user=request.user
    )

    if not created:
        like.delete()

    next_url = request.POST.get('next') or request.META.get('HTTP_REFERER') or '/'
    return redirect(next_url)


# ✅ プロフィール編集（画面表示のみ）
@login_required
def edit_profile(request):
    return render(request, "fluffy/mypage_rite.html")



from django.core.mail import send_mail
from django.conf import settings
from django.shortcuts import render, redirect


def contact(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        message = request.POST.get("message")

        send_mail(
            subject=f"【お問い合わせ】{name}",
            message=f"送信者: {name}\n返信先: {email}\n\n{message}",
            from_email=settings.DEFAULT_FROM_EMAIL,          # ✅ 本物
            recipient_list=[settings.EMAIL_HOST_USER],      # ✅ 本物
            fail_silently=False,
        )

        return redirect("fluffy:contact_done")

    return render(request, "contact.html")


# ✅ お問い合わせ送信完了画面
def contact_done_view(request):
    return render(request, "contact_done.html")

