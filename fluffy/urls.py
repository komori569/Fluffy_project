from django.urls import path
from . import views

app_name = 'fluffy'

urlpatterns = [

    # トップページ
    path('', views.IndexView.as_view(), name='index'),

    # 投稿
    path('post/', views.CreateFluffyView.as_view(), name='post'),
    path('post_done/', views.PostSuccessView.as_view(), name='post_done'),

    # カテゴリ別一覧
    path('fluffy/<int:category>/', views.CategoryView.as_view(), name='fluffy_cat'),

    # ユーザー別投稿一覧
    path('user-list/<int:user>/', views.UserView.as_view(), name='user_list'),

    # 詳細ページ
    path('fluffy-detail/<int:pk>/', views.DetailView.as_view(), name='fluffy_detail'),

    # 削除
    path('fluffy-delete/<int:pk>/', views.FluffyDeleteView.as_view(), name='fluffy_delete'),

    # ✅ マイページ
    path('mypage/', views.MypageView.as_view(), name='mypage'),

    # プロフィール編集
    path("mypage-rite/", views.edit_profile, name="mypage_rite"),

    # ✅ いいね切り替え
    path("fluffy/<int:pk>/like/", views.like_toggle, name="like_toggle"),

    # ✅ お問い合わせフォーム
    path("contact/", views.contact, name="contact"),

    # ✅ お問い合わせ送信完了画面（※これが今まで無かった）
    path("contact/done/", views.contact_done_view, name="contact_done"),
]
