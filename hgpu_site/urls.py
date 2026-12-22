"""
URL configuration for hgpu_site project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from posts.views import *
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', main, name='main'),
    path('index/', index),
    # Меню УНИВЕРСИТЕТ
    path('sveden/', sveden, name='sveden'),
    # Сведения об образовательной организации 
    path('sveden/common', common, name='common'),
    path('sveden/struct', struct, name='struct'),
    path('sveden/document', document,  name='document'),
    path('sveden/education', education, name='education'),
    path('sveden/education/mag_opop', mag_opop, name='mag_opop'),
    path('sveden/education/bak_opop', bak_opop, name='bak_opop'),
    path('sveden/eduStandarts', eduStandarts, name='eduStandarts'),
    path('sveden/managers', managers, name='managers'),
    path('sveden/employees', employees, name='employees'),
    path('sveden/objects', objects, name='objects'),
    path('sveden/grants', grants, name='grants'),
    path('sveden/paid_edu', paid_edu, name='paid_edu'),
    path('sveden/budget', budget, name='budget'),
    path('sveden/vacant', vacant, name='vacant'),
    path('sveden/inter', inter, name='inter'),
    path('sveden/catering', catering, name='catering'),
    # Сведения об образовательной организации  -- END --
    path('rabota_v_hgpu', rabota_v_hgpu, name='rabota_v_hgpu'),
    path('partners', partners, name='partners'),
    path('mediapedagogika', mediapedagogika, name='mediapedagogika'),
    path('antiterror', antiterror, name='antiterror'),
    path('protivodeistvie-corrupcii', anti_corruption, name='anti_corruption'),
    path('institutes/<str:institute_name>', institut, name='institute'),
    path('contacts', contacts, name='contacts'),

    # ОБРАЗОВАНИЕ
    path('gup', gup, name='gup'),
    path('career', career, name='career'),
    path('practice', practice, name='practice'),
    path('', include('education.urls', namespace='education')),
    # НАУКА
    path('science/grants', grants, name='sci_grants'),
    path('science/centr-rao', centr_rao, name='centr_rao'),
    path('science/sci_tech_consil', sci_tech_consil, name='sci_tech_consil'),
    path('science/uchsovet', uchsovet, name='uchsovet'),
    path('science/ebs_library', ebs_library, name='ebs_library'),
    path('science/sci_schools', sci_schools, name='sci_schools'),
    path('science/dis_consil', dis_consil, name='dis_consil'),
    path('science/dis_consil/<str:dis_consil_child_page>', dis_consil, name='dis_consil'),
    path('science/sovet_molodyh_uchenyh', sovet_molodyh_uchenyh, name='sovet_molodyh_uchenyh'),
    path('science/stud_lab', stud_lab, name='stud_lab'),
    path('science/quantum', quantum, name='quantum'),
    path('science/man', man, name='man'),
    path('science/vestnik_hgpu', vestnik, name='vestnik'),
    path('science/gos_zadanija', gos_zadanija, name='gos_zadanija'),
    path('science/gos_zadanija/<str:gos_zadanija_child_page>', gos_zadanija, name='gos_zadanija'),
    path('science/asp-and-doc', asp_doc, name='asp_doc'),
    path('science/asp-and-doc/asp', asp, name='asp'),
    # СТУД. ЖИЗНЬ 
    # МЕДИА
    path('media', media, name='media'),
    path('media/universitet_v_smi', universitet_v_smi, name='universitet_v_smi'),
    path('media/blog_rectora', blog_rectora, name='blog_rectora'),
    path('rector-page', rector_page, name='rector_page'),
    path('center-life', center_life, name='center_life'),
    # Студенческая жизнь
    path('studlife/psycho_support', psycho_support, name='psycho_support'),
    path('studlife/teatr-grani', teatr_grani, name='teatr_grani'),
    # Служебные приложения
    path('ckeditor/', include('ckeditor_uploader.urls')),
    path('test', test, name='test'),
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
