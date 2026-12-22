from django.shortcuts import render
from django.http import HttpResponseNotFound

def pageNotFoun(request, exception):
    return HttpResponseNotFound(request,'404.html')

def main(requests):
    return render(requests, 'main.html')

def index(requests):
    return render(requests, 'posts/index.html')

def sveden(requests):
    return render(requests, 'sveden.html')

def common(requests):
    return render(requests, 'common.html') #Основные сведения

def struct(requests):
    return render(requests, 'struct.html') #Структура и органы управления образовательной организацией

def document(requests):
    return render(requests, 'documents.html') #Документы

def education(requests):
    return render(requests, 'education.html') #Образование

def mag_opop(requests):
    return render(requests, 'mag_opop.html')

def bak_opop(requests):
    return render(requests, 'bak_opop.html')

def eduStandarts(requests):
    return render(requests, 'eduStandarts.html') #Образовательные стандарты и требования

def managers(requests):
    return render(requests, 'managers.html') #Руководство

def employees(requests):
    # if HttpResponseNotFound:
    #     return render(requests,'404.html')     # Рабочая тема!
    return render(requests, 'employees.html') #Педагогический состав

def objects(requests):
    return render(requests, 'objects.html') #Материально-техническое обеспечение и

def grants(requests):
    return render(requests, 'grants.html') #Стипендии и меры 

def paid_edu(requests):
    return render(requests, 'paid-edu.html') #Платные образовательные услуги

def budget(requests):
    return render(requests, 'budget.html') #Финансово-хозяйственная деятельность

def vacant(requests):
    return render(requests, 'vacant.html') #Вакантные места для приема (перевода)

def inter(requests):
    return render(requests, 'inter.html') #Международное сотрудничество

def catering(requests):
    return render(requests, 'catering.html') #Организация питания

def career(requests):
    return render(requests, 'career.html')

def media(requests):
    return render(requests, 'templates_media/media.html')

def universitet_v_smi(requests):
    return render(requests, 'templates_media/universitet_v_smi.html')

def blog_rectora(requests):
    return render(requests, 'templates_media/blog-rectora.html')

def anti_corruption(requests):
    return render(requests, 'anti-corruption.html')

def rabota_v_hgpu(requests):
    return render(requests, 'rabota-v-hgpu.html')

def partners(requests):
    return render(requests, 'partners.html')

def mediapedagogika(requests):
    return render(requests, 'mediapedagogika.html')

def institut(requests, institute_name):
    return render(requests, f'templates_institutes/{institute_name}.html')

def test(requests):
    return render(requests, 'test.html')

def gup(requests):
    return render(requests, 'gup.html') #График учебного процесса

def antiterror(requests):
    return render(requests, 'antiterror.html')

def psycho_support(requests):
    return render(requests, 'templates_studlife/psycho_support.html')

def teatr_grani(requests):
    return render(requests, 'templates_studlife/teatr-grani.html')

def rector_page(requests):
    return render(requests, 'rector-page.html')

def center_life(requests):
    return render(requests, 'center-life.html')

def sci_grants(requests):
    return render(requests, 'templates_science/grants.html')

def centr_rao(requests):
    return render(requests, 'templates_science/centr_rao.html')

def sci_tech_consil(requests):
    return render(requests, 'templates_science/sci_tech_consil.html')

def dis_consil(requests, dis_consil_child_page=None):
    if dis_consil_child_page:
        return render(requests, f'templates_science/{dis_consil_child_page}.html')
    return render(requests, 'templates_science/dis_consil.html')

def sovet_molodyh_uchenyh(requests):
    return render(requests, 'templates_science/sovet_molodyh_uchenyh.html')

def stud_lab(requests):
    return render(requests, 'templates_science/stud_lab.html')

def quantum(requests):
    return render(requests, 'templates_science/quantum.html')

def man(requests):
    return render(requests, 'templates_science/man.html')

def sci_schools(requests):
    return render(requests, 'templates_science/sci_schools.html')

def uchsovet(requests):
    return render(requests, 'templates_science/uchsovet.html')

def ebs_library(requests):
    return render(requests, 'templates_science/ebs_library.html')

def vestnik(requests):
    return render(requests, 'templates_science/vestnik.html')

def contacts(requests):
    return render(requests, 'contacts.html')

def gos_zadanija(requests, gos_zadanija_child_page=None):
    if gos_zadanija_child_page:
        return render(requests, f'templates_science/{gos_zadanija_child_page}.html')
    return render(requests, 'templates_science/gos_zadanija.html')

def practice(requests):
    return render(requests, 'templates_education/practice.html')

def asp_doc(requests):
    return render(requests, 'templates_science/asp-and-doc.html')

def asp(requests):
    return render(requests, 'templates_science/asp.html')