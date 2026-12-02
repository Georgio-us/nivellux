from build_english_secondary import build_secondary
from build_detail_pages import build_details, detail_url
from english_content import HOME, QUICK, DETAIL, UI
from site_languages import LANGUAGES, SITE, HEADER_STYLE, PHONE, alternates, language_links, language_picker
from pathlib import Path
import json
from html import escape
import re

root = Path(__file__).resolve().parents[1]
copy = {
'ru': dict(nav=['Услуги','Проекты','Процесс','Контакты'], menu='Открыть меню', estimate='Получить смету', hero='Ремонт в <br>Валенсии', sub='От проекта до готового пространства. Квартиры, дома и коммерческие помещения.', discuss='Обсудить проект', works='Смотреть работы', services='Наши услуги', services_intro='Продуманный ремонт начинается с понятной задачи и точного плана работ.', feature='Комплексный ремонт', feature_desc='Ведём проект от подготовки помещения до финальной отделки.', detail='Подробнее', other=['Отдельные строительные работы','Коммерческие помещения','Инженерные системы'], other_desc=['От демонтажа до отделки','Под задачи вашего бизнеса','Электрика, сантехника и климат'], projects='Реализованные проекты', projects_intro='Посмотрите на объекты и детали выполненных работ.', cases=['Квартира • Ruzafa','Дом • El Cabanyal','Ресторан • Valencia','Салон красоты • Valencia'], process='Как мы работаем', process_intro='Каждый этап обсуждаем заранее. Вы понимаете, что происходит на объекте.', steps=['Обсуждаем задачу','Составляем смету','Выполняем работы','Сдаём результат'], step_desc=['Уточняем цели, объём и пожелания.','Фиксируем состав работ и порядок этапов.','Координируем специалистов и материалы.','Проверяем результат вместе с вами.'], faq='Частые вопросы', questions=[('Как получить смету?','Опишите объект и планируемые работы в форме. Мы свяжемся с вами и уточним детали для расчёта.'),('Можно ли заказать отдельные работы?','Да. Выполняем отдельные строительные и отделочные работы, а также комплексный ремонт.'),('Работаете ли вы с коммерческими помещениями?','Да, обсудим задачи помещения, состав работ и необходимые технические решения.')], journal='Полезные материалы', all_articles='Все статьи', articles=[('Стоимость ремонта в Валенсии: разбор сметы','/ru/blog/stoimost-remonta-valencia-2026-razbor-smety/'),('Разрешение на ремонт в Валенсии','/ru/blog/licencia-de-obra-valencia/')], contact='Обсудим ваш проект?', contact_sub='Расскажите о задаче — поможем определить следующий шаг.', privacy='Политика конфиденциальности', rights='Все права защищены.', case_action='Открыть проект'),
'es': dict(nav=['Servicios','Proyectos','Proceso','Contacto'], menu='Abrir menú', estimate='Pedir presupuesto', hero='Reformas en <br>Valencia', sub='Del proyecto al espacio terminado. Viviendas y locales comerciales.', discuss='Hablemos de su proyecto', works='Ver proyectos', services='Nuestros servicios', services_intro='Una buena reforma empieza con un objetivo claro y un plan de trabajo preciso.', feature='Reforma integral', feature_desc='Coordinamos el proyecto desde la preparación hasta los acabados.', detail='Ver servicio', other=['Trabajos de construcción','Locales comerciales','Instalaciones'], other_desc=['De la demolición a los acabados','Espacios para su negocio','Electricidad, fontanería y clima'], projects='Proyectos realizados', projects_intro='Explore los espacios y los detalles de nuestros trabajos.', cases=['Piso • Ruzafa','Casa • El Cabanyal','Restaurante • Valencia','Salón de belleza • Valencia'], process='Cómo trabajamos', process_intro='Acordamos cada etapa de antemano para que sepa qué sucede en la obra.', steps=['Definimos el objetivo','Preparamos el presupuesto','Realizamos la obra','Revisamos la entrega'], step_desc=['Escuchamos sus necesidades y analizamos el espacio.','Detallamos los trabajos y sus fases.','Coordinamos el equipo y los materiales.','Revisamos juntos el resultado.'], faq='Preguntas frecuentes', questions=[('¿Cómo puedo solicitar un presupuesto?','Describa el inmueble y los trabajos previstos en el formulario. Le contactaremos para concretar los detalles.'),('¿Realizan trabajos parciales?','Sí. Hacemos trabajos concretos de construcción y acabados, además de reformas integrales.'),('¿Trabajan en locales comerciales?','Sí. Estudiamos las necesidades del espacio y las soluciones técnicas necesarias.')], journal='Ideas y consejos', all_articles='Todos los artículos', articles=[('Precios de reforma en Valencia: análisis de un presupuesto','/es/blog/precios-reforma-valencia-2026/'),('Licencias de reforma en Valencia','/es/blog/licencia-reforma-valencia-2026-guia/')], contact='¿Hablamos de su proyecto?', contact_sub='Cuéntenos qué necesita y le ayudaremos a definir el siguiente paso.', privacy='Política de privacidad', rights='Todos los derechos reservados.', case_action='Ver proyecto'),
'uk': dict(nav=['Послуги','Проєкти','Процес','Контакти'], menu='Відкрити меню', estimate='Отримати кошторис', hero='Ремонт у <br>Валенсії', sub='Від проєкту до готового простору. Квартири, будинки й комерційні приміщення.', discuss='Обговорити проєкт', works='Дивитися роботи', services='Наші послуги', services_intro='Продуманий ремонт починається зі зрозумілого завдання та плану робіт.', feature='Комплексний ремонт', feature_desc='Ведемо проєкт від підготовки приміщення до фінального оздоблення.', detail='Детальніше', other=['Окремі будівельні роботи','Комерційні приміщення','Інженерні системи'], other_desc=['Від демонтажу до оздоблення','Простір для вашого бізнесу','Електрика, сантехніка та клімат'], projects='Реалізовані проєкти', projects_intro='Перегляньте об’єкти та деталі виконаних робіт.', cases=['Квартира • Ruzafa','Будинок • El Cabanyal','Ресторан • Valencia','Салон краси • Valencia'], process='Як ми працюємо', process_intro='Кожен етап обговорюємо заздалегідь. Ви знаєте, що відбувається на об’єкті.', steps=['Обговорюємо завдання','Складаємо кошторис','Виконуємо роботи','Здаємо результат'], step_desc=['Уточнюємо цілі, обсяг і побажання.','Фіксуємо склад робіт і порядок етапів.','Координуємо фахівців і матеріали.','Перевіряємо результат разом із вами.'], faq='Поширені запитання', questions=[('Як отримати кошторис?','Опишіть об’єкт і заплановані роботи у формі. Ми зв’яжемося з вами й уточнимо деталі.'),('Чи можна замовити окремі роботи?','Так. Виконуємо окремі будівельні й оздоблювальні роботи та комплексний ремонт.'),('Чи працюєте з комерційними приміщеннями?','Так, обговоримо завдання приміщення, склад робіт і технічні рішення.')], journal='Корисні матеріали', all_articles='Усі статті', articles=[('Вартість ремонту у Валенсії: розбір кошторису','/uk/blog/vartist-remontu-valensii-2026/'),('Дозвіл на ремонт у Валенсії','/uk/blog/licenziia-remont-valensii-2026-hid/')], contact='Обговоримо ваш проєкт?', contact_sub='Розкажіть про завдання — допоможемо визначити наступний крок.', privacy='Політика конфіденційності', rights='Усі права захищені.', case_action='Відкрити проєкт')
}

def e(s): return escape(s, quote=True)
quick_copy = {
    'ru': dict(kicker='ПРОСТРАНСТВО / 01', quote='Смета онлайн', quote_sub='Три параметра для начала расчёта', obj='Объект', area='Площадь', work='Работы', send='Запросить расчёт', note='Ответим после уточнения деталей', preview='Смотреть работы', preview_name='Дом · El Cabanyal', objects=['Квартира','Дом','Коммерция'], areas=['До 50 м²','50–100 м²','100–150 м²','150–200 м²','200+ м²'], works=['Под ключ','Демонтаж','Электрика','Сантехника','Отделка']),
    'es': dict(kicker='ESPACIO / 01', quote='Presupuesto online', quote_sub='Tres datos para iniciar el presupuesto', obj='Inmueble', area='Superficie', work='Trabajos', send='Solicitar presupuesto', note='Responderemos tras concretar los detalles', preview='Ver proyectos', preview_name='Casa · El Cabanyal', objects=['Piso','Casa','Local'], areas=['Hasta 50 m²','50–100 m²','100–150 m²','150–200 m²','200+ m²'], works=['Integral','Demolición','Electricidad','Fontanería','Acabados']),
    'uk': dict(kicker='ПРОСТІР / 01', quote='Кошторис онлайн', quote_sub='Три параметри для початку розрахунку', obj='Об’єкт', area='Площа', work='Роботи', send='Запросити кошторис', note='Відповімо після уточнення деталей', preview='Дивитися роботи', preview_name='Будинок · El Cabanyal', objects=['Квартира','Будинок','Комерція'], areas=['До 50 м²','50–100 м²','100–150 м²','150–200 м²','200+ м²'], works=['Під ключ','Демонтаж','Електрика','Сантехніка','Оздоблення']),
}
detail_copy = {
    'ru': dict(service_label='Выберите формат работ', service_points=['Один план работ','Понятный состав сметы','Согласование этапов'], service_cards=[('Отдельные работы','Демонтаж, электрика, сантехника и отделка — когда нужен конкретный этап ремонта.'),('Коммерческие пространства','Ремонт помещений с учётом задач бизнеса, планировки и технических требований.'),('Инженерные системы','Электрика, водоснабжение и климатические решения для вашего пространства.')], project_note='Откройте проект, чтобы рассмотреть детали', process_label='От первой задачи до готового пространства', process_results=['Результат: понятная задача','Результат: состав работ','Результат: выполненные этапы','Результат: проверенный объект'], estimate_title='Что входит в обсуждение сметы', estimate_intro='Сначала разбираемся в объекте и объёме работ. Так легче сравнивать решения и принимать решения до начала ремонта.', estimate_items=[('01','Объект','Тип помещения, площадь и текущее состояние.'),('02','Работы','Какие этапы нужны: отдельные работы или ремонт под ключ.'),('03','Материалы','Пожелания к отделке и решения, которые влияют на состав работ.'),('04','Порядок','Последовательность этапов и вопросы, которые нужно согласовать.')], estimate_action='Начать с параметров объекта', faq_intro='Короткие ответы перед первым разговором. Если задача нестандартная — обсудим её отдельно.', faqs=[('Как получить смету?','Выберите тип объекта, площадь и работы в форме. Мы свяжемся с вами, уточним состояние помещения и пожелания, затем подготовим расчёт.'),('Можно ли заказать только часть работ?','Да. Можно обсудить отдельный этап — например, демонтаж, электрику, сантехнику или отделку. Состав работ согласуем под вашу задачу.'),('Когда становится понятен состав работ?','После разговора об объекте и его состоянии. До начала работ обсуждаем этапы и то, что входит в смету.'),('Что делать, если планы изменятся во время ремонта?','Новые пожелания обсуждаем отдельно: уточняем, как они влияют на работы, материалы и порядок этапов.'),('Работаете ли вы с коммерческими помещениями?','Да. Обсудим назначение помещения, планируемые работы и технические требования вашего проекта.'),('С чего начать, если у меня пока нет проекта?','Расскажите, какое пространство хотите получить и что уже известно об объекте. Поможем определить следующий шаг.')], contact_eyebrow='ЕСТЬ ОБЪЕКТ И ИДЕЯ?', contact_title='Давайте разберём ваш проект.', contact_intro='Квартира, дом или коммерческое помещение — начнём с задачи и договоримся, что нужно для расчёта.', contact_quote='Запросить смету', contact_call='Позвонить', contact_email='Написать на почту', footer_desc='Ремонт жилых и коммерческих пространств в Валенсии.', footer_nav='Навигация', footer_contacts='Контакты', footer_lang='Язык сайта'),
    'es': dict(service_label='Elija el tipo de trabajo', service_points=['Un plan de obra','Presupuesto claro','Fases acordadas'], service_cards=[('Trabajos concretos','Demolición, electricidad, fontanería y acabados cuando necesita una fase específica.'),('Espacios comerciales','Reformas pensadas para la actividad, la distribución y los requisitos técnicos del local.'),('Instalaciones','Electricidad, agua y climatización adaptadas a su espacio.')], project_note='Abra un proyecto para ver los detalles', process_label='De la primera idea al espacio terminado', process_results=['Resultado: objetivo definido','Resultado: alcance de obra','Resultado: fases ejecutadas','Resultado: espacio revisado'], estimate_title='Qué definimos para el presupuesto', estimate_intro='Primero estudiamos el inmueble y el alcance de la obra. Así podrá comparar soluciones y decidir antes de empezar.', estimate_items=[('01','Inmueble','Tipo de espacio, superficie y estado actual.'),('02','Trabajos','Fases necesarias: trabajos concretos o reforma integral.'),('03','Materiales','Preferencias de acabados y decisiones que afectan a la obra.'),('04','Orden','Secuencia de fases y aspectos que debemos acordar.')], estimate_action='Empezar con los datos del inmueble', faq_intro='Respuestas breves antes de hablar. Si su caso es especial, lo estudiamos juntos.', faqs=[('¿Cómo puedo pedir un presupuesto?','Indique el tipo de inmueble, la superficie y los trabajos en el formulario. Le contactaremos para conocer el estado del espacio y preparar el cálculo.'),('¿Puedo contratar solo una parte de la obra?','Sí. Podemos estudiar una fase concreta, como demolición, electricidad, fontanería o acabados, según sus necesidades.'),('¿Cuándo se define el alcance de la obra?','Después de conocer el inmueble y su estado. Antes de empezar, revisamos las fases y lo que incluye el presupuesto.'),('¿Qué pasa si cambian mis planes durante la obra?','Hablamos de los cambios por separado y aclaramos cómo afectan a los trabajos, materiales y fases.'),('¿Trabajáis en locales comerciales?','Sí. Estudiamos el uso del local, la obra prevista y las necesidades técnicas del proyecto.'),('¿Por dónde empiezo si aún no tengo proyecto?','Cuéntenos qué espacio quiere conseguir y qué sabe del inmueble. Le ayudaremos a definir el siguiente paso.')], contact_eyebrow='¿TIENE UN ESPACIO EN MENTE?', contact_title='Hablemos de su proyecto.', contact_intro='Vivienda o local comercial: empezamos por su objetivo y concretamos lo necesario para preparar el presupuesto.', contact_quote='Pedir presupuesto', contact_call='Llamar', contact_email='Escribir por email', footer_desc='Reformas de espacios residenciales y comerciales en Valencia.', footer_nav='Navegación', footer_contacts='Contacto', footer_lang='Idioma del sitio'),
    'uk': dict(service_label='Оберіть формат робіт', service_points=['Єдиний план робіт','Зрозумілий кошторис','Узгоджені етапи'], service_cards=[('Окремі роботи','Демонтаж, електрика, сантехніка й оздоблення, коли потрібен конкретний етап.'),('Комерційні простори','Ремонт з урахуванням завдань бізнесу, планування й технічних вимог.'),('Інженерні системи','Електрика, водопостачання та кліматичні рішення для вашого простору.')], project_note='Відкрийте проєкт, щоб розглянути деталі', process_label='Від першого завдання до готового простору', process_results=['Результат: зрозуміле завдання','Результат: склад робіт','Результат: виконані етапи','Результат: перевірений об’єкт'], estimate_title='Що обговорюємо для кошторису', estimate_intro='Спочатку розбираємося в об’єкті й обсязі робіт. Так легше порівняти рішення та визначитися до початку ремонту.', estimate_items=[('01','Об’єкт','Тип приміщення, площа й поточний стан.'),('02','Роботи','Потрібні етапи: окремі роботи чи ремонт під ключ.'),('03','Матеріали','Побажання до оздоблення й рішення, що впливають на роботи.'),('04','Порядок','Послідовність етапів і питання для узгодження.')], estimate_action='Почати з параметрів об’єкта', faq_intro='Короткі відповіді перед першою розмовою. Незвичне завдання обговоримо окремо.', faqs=[('Як отримати кошторис?','Вкажіть тип об’єкта, площу та роботи у формі. Ми зв’яжемося з вами, уточнимо стан приміщення й побажання та підготуємо розрахунок.'),('Чи можна замовити лише частину робіт?','Так. Можна обговорити окремий етап: демонтаж, електрику, сантехніку чи оздоблення.'),('Коли стає зрозумілим склад робіт?','Після розмови про об’єкт і його стан. Перед початком обговорюємо етапи та зміст кошторису.'),('Що робити, якщо плани зміняться під час ремонту?','Нові побажання обговорюємо окремо та уточнюємо їхній вплив на роботи, матеріали й порядок етапів.'),('Чи працюєте з комерційними приміщеннями?','Так. Обговоримо призначення приміщення, заплановані роботи й технічні вимоги проєкту.'),('З чого почати, якщо проєкту ще немає?','Розкажіть, який простір хочете отримати і що вже відомо про об’єкт. Допоможемо визначити наступний крок.')], contact_eyebrow='Є ОБ’ЄКТ ТА ІДЕЯ?', contact_title='Обговорімо ваш проєкт.', contact_intro='Квартира, будинок чи комерційне приміщення — почнемо із завдання та визначимо, що потрібно для кошторису.', contact_quote='Запросити кошторис', contact_call='Зателефонувати', contact_email='Написати на пошту', footer_desc='Ремонт житлових і комерційних просторів у Валенсії.', footer_nav='Навігація', footer_contacts='Контакти', footer_lang='Мова сайту'),
}
copy['en'] = HOME
quick_copy['en'] = QUICK
detail_copy['en'] = DETAIL
home_paths = {lang: f'/{lang}/' for lang in LANGUAGES}


def quote_select(label, name, values, labels, index):
    opts = ''.join(f'<option value="{e(value)}">{e(text)}</option>' for value,text in zip(values, labels))
    return f'<label class="v4-quote-field"><span class="v4-quote-field-label"><b>0{index}</b> {e(label)}</span><select name="{name}" aria-label="{e(label)}">{opts}</select></label>'
def wordmark(): return '<span class="v4-wordmark"><span>NIVEL</span>LUX</span>'
def nav_items(d, mobile=False):
    cls = 'mobile-nav-link' if mobile else ''
    return ''.join(f'<a class="{cls}" href="#{id}">{e(label)}</a>' for id,label in zip(['services','portfolio','process','contact'], d['nav']))
def langs(lang):
    return language_links(home_paths, lang, compact=True)

def estimate_picker(lang):
    q = quick_copy[lang]
    estimate_help = {'ru': 'Укажите параметры — подготовим предварительный расчёт', 'es': 'Indique los datos para solicitar un presupuesto preliminar', 'uk': 'Вкажіть параметри, щоб запросити попередній кошторис', 'en': 'Start with the property, its size and the work you need.'}[lang]
    quote_fields = ''.join([
        quote_select(q['obj'], 'quick_object', ['apartment','house','commercial'], q['objects'], 1),
        quote_select(q['area'], 'quick_area', ['50','100','150','200','200+'], q['areas'], 2),
        quote_select(q['work'], 'quick_work', ['turnkey','demolition','electro','plumbing','plastering'], q['works'], 3),
    ])
    return f'''<form class="v4-quote" id="v4-quick-quote" aria-labelledby="quick-quote-title"><div class="v4-quote-heading"><span class="v4-quote-icon" aria-hidden="true"><svg viewBox="0 0 42 42" fill="none"><path d="M8 5h26v32H8zM8 13h8m-8 8h5m-5 8h8m13-24v32" stroke="currentColor" stroke-width="2"/></svg></span><div><h2 id="quick-quote-title">{e(q['quote'])}</h2><p>{e(estimate_help)}</p></div></div><div class="v4-quote-fields">{quote_fields}</div><div class="v4-quote-action"><button type="submit">{e(q['send'])}<span aria-hidden="true">+</span></button><small>{e(q['note'])}</small></div></form>'''

def body(lang,d):
    x = detail_copy[lang]
    estimate_cta = {'ru': 'Рассчитать смету', 'es': 'Calcular presupuesto', 'uk': 'Розрахувати кошторис', 'en': 'Request an estimate'}[lang]
    separate_works, commercial = (entry[0] for entry in x['service_cards'][:2])
    service_shortcuts = [
        ('complex', d['feature'], 'M3 10.5 12 3l9 7.5V21H3z M9 21v-7h6v7'),
        ('consultation', separate_works, 'm3 17 10-10 4 4L7 21H3z M13 7l3-3 4 4-3 3 M8 12l2 2 M11 9l2 2'),
        ('commercial', commercial, 'M3 21h18 M5 21V10m14 11V10 M3 10l2-6h14l2 6 M3 10c0 3 4 3 4 0 0 3 5 3 5 0 0 3 5 3 5 0 0 3 4 3 4 0 M9 21v-6h6v6'),
    ]
    shortcut_links = ''.join(
        f'<a href="{detail_url(lang, "services", key)}">'
        f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" '
        f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{icon}"/></svg>'
        f'<span>{e(label)}</span></a>'
        for key, label, icon in service_shortcuts
    )
    illustrative = {'ru': 'Фото для иллюстрации', 'es': 'Imagen ilustrativa', 'uk': 'Ілюстративне фото', 'en': 'Illustrative photo'}[lang]
    extra_cases = {
        'ru': ('Апартаменты · Ciutat Vella', 'Квартира · L’Eixample'),
        'es': ('Apartamento · Ciutat Vella', 'Piso · L’Eixample'),
        'uk': ('Апартаменти · Ciutat Vella', 'Квартира · L’Eixample'),
        'en': ('Apartment · Ciutat Vella', 'Apartment · L’Eixample'),
    }[lang]
    names = d['cases']
    case_cards = [
        (2, names[1], '/assets/case_townhouse/second.jpeg', False),
        (1, names[0], '/assets/case_house/Title.jpeg', False),
        (3, names[2], '/assets/case_sheila/fourth.jpg', False),
        (5, names[3], '/assets/case_misha/fifth.jpg', False),
        (4, extra_cases[0], 'https://images.unsplash.com/photo-1600210492486-724fe5c67fb0?auto=format&fit=crop&w=960&q=80', True),
        (6, extra_cases[1], 'https://images.unsplash.com/photo-1522708323590-d24dbb6b0267?auto=format&fit=crop&w=960&q=80', True),
    ]

    def render_case(project_id, name, image, stock):
        note = f'<small class="v4-case-stock">{e(illustrative)}</small>' if stock else ''
        return f"""<a class="v4-project" href="{detail_url(lang, 'projects', project_id)}" aria-label="{e(d['case_action'])}: {e(name)}"><img src="{e(image)}" loading="lazy" decoding="async" alt=""><span class="v4-project-caption"><span>{e(name)}</span>{note}</span></a>"""

    service_rows = ''.join(f'<a class="v4-service-row" href="{detail_url(lang, "services", modal)}" id="service-format-{modal}"><span><strong>{e(title)}</strong><small>{e(desc)}</small><em>{e(d["detail"])}</em></span></a>' for (title,desc),modal in zip(x['service_cards'],['consultation','commercial','engineering']))
    projects = ''.join(render_case(*case) for case in case_cards)
    steps = ''.join(f'<li><span>0{i+1}</span><h3>{e(title)}</h3><p>{e(desc)}</p><small>{e(result)}</small></li>' for i,(title,desc,result) in enumerate(zip(d['steps'],d['step_desc'],x['process_results'])))
    faqs = ''.join(f'<div class="faq-item v4-faq-item"><button type="button" aria-expanded="false"><span>{e(q)}</span><span aria-hidden="true">+</span></button><div class="faq-content">{e(a)}</div></div>' for q,a in x['faqs'])
    estimate_items = ''.join(f'<li><span>{no}</span><strong>{e(title)}</strong><p>{e(desc)}</p></li>' for no,title,desc in x['estimate_items'])
    articles = ''.join(f'<a class="v4-article" href="{url}"><span class="v4-article-no">0{i+1}</span><strong>{e(title)}</strong></a>' for i,(title,url) in enumerate(d['articles']))
    return f'''<div class="v4-site">
<header class="v4-header"><div class="v4-wrap v4-header-inner"><a href="/{lang}/" aria-label="NIVELLUX" class="v4-logo">{wordmark()}</a><nav class="v4-nav" aria-label="Navigation">{nav_items(d)}</nav><div class="v4-header-right"><div class="v4-langs">{langs(lang)}</div>{PHONE}{language_picker(home_paths, lang)}<button class="v4-header-cta nl-open-estimate" type="button">{e(d['estimate'])}</button><button id="mobile-menu-btn" class="v4-menu-toggle" type="button" aria-controls="mobile-menu-panel" aria-expanded="false" aria-label="{e(d['menu'])}"><span id="mobile-menu-icon-open-wrap"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="square" aria-hidden="true"><path d="M3 6h18M3 12h18M3 18h18"/></svg></span><span id="mobile-menu-icon-close-wrap" class="hidden"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M4 4l16 16M20 4L4 20"/></svg></span></button></div></div><div id="mobile-menu-panel" class="v4-mobile-menu hidden"><nav aria-label="Mobile navigation">{nav_items(d,True)}</nav><button class="nl-open-estimate" type="button">{e(d['estimate'])} </button></div></header>
<main>
<section class="v4-hero" aria-labelledby="hero-title">
  <div class="v4-hero-scene">
    <div class="v4-hero-image">
      <picture>
        <source media="(max-width: 760px)" srcset="/assets/case_townhouse/hero-portrait.webp">
        <img src="/assets/case_townhouse/hero-wide.webp" width="1600" height="900" alt="" fetchpriority="high" decoding="async">
      </picture>
    </div>
    <div class="v4-wrap v4-hero-inner">
      <div class="v4-hero-copy">
        <h1 id="hero-title">{d['hero']}</h1>
        <p>{e(d['sub'])}</p>
        <div class="v4-hero-primary">
          <button type="button" class="v4-open-calculator" aria-haspopup="dialog" aria-controls="estimate-modal">{e(estimate_cta)}</button>
        </div>
      </div>
    </div>
  </div>
  <nav class="v4-hero-services" aria-label="{e(d['services'])}">
    <div class="v4-wrap">{shortcut_links}</div>
  </nav>
  <div class="v4-hero-work-link"><a href="#portfolio">{e(d['works'])}</a></div>
</section>
<section id="services" class="v4-services" aria-labelledby="services-title"><div class="v4-wrap v4-services-inner"><div class="v4-services-head"><h2 id="services-title">{e(d['services'])}</h2><p>{e(d['services_intro'])}</p></div><a class="v4-service-feature" href="{detail_url(lang, 'services', 'complex')}"><span class="v4-service-feature-image"><img src="/assets/case_townhouse/second.jpeg" alt="" loading="lazy" decoding="async"></span><span class="v4-service-feature-content"><strong>{e(d['feature'])}</strong><small>{e(d['feature_desc'])}</small><span class="v4-service-feature-points">{''.join(f'<span>{e(t)}</span>' for t in x['service_points'])}</span><em>{e(d['detail'])}</em></span></a><div class="v4-service-list"><span class="v4-service-list-label">{e(x['service_label'])}</span>{service_rows}</div></div></section>
<section id="portfolio" class="v4-portfolio" aria-labelledby="portfolio-title"><div class="v4-wrap"><div class="v4-section-head"><h2 id="portfolio-title">{e(d['projects'])}</h2></div><div class="v4-project-grid">{projects}</div></div></section>
<section id="process" class="v4-process" aria-labelledby="process-title"><div class="v4-wrap"><div class="v4-section-head"><div><h2 id="process-title">{e(d['process'])}</h2><p>{e(x['process_label'])}. {e(d['process_intro'])}</p></div></div><ol class="v4-process-list">{steps}</ol></div></section>
<div class="v4-planning-band"><div class="v4-wrap v4-planning">
<section class="v4-scope" aria-labelledby="scope-title"><div class="v4-wrap"><div class="v4-scope-head"><div><h2 id="scope-title">{e(x['estimate_title'])}</h2><p>{e(x['estimate_intro'])}</p></div><button class="nl-open-estimate" type="button">{e(x['estimate_action'])}</button></div><ol class="v4-scope-list">{estimate_items}</ol></div></section>
<section id="faq" class="v4-faq" aria-labelledby="faq-title"><div class="v4-wrap v4-faq-grid"><div><h2 id="faq-title">{e(d['faq'])}</h2><p class="v4-faq-intro">{e(x['faq_intro'])}</p></div><div class="v4-faq-list">{faqs}</div></div></section>
</div></div>
<section id="blog" class="v4-blog" aria-labelledby="blog-title"><div class="v4-wrap v4-blog-grid"><div><h2 id="blog-title">{e(d['journal'])}</h2><a href="/{lang}/blog/" class="v4-text-link">{e(d['all_articles'])}</a></div><div class="v4-article-list">{articles}</div></div></section>
<section id="contact" class="v4-contact" aria-labelledby="contact-title"><div class="v4-wrap v4-contact-inner"><div class="v4-contact-lead"><span class="v4-contact-eyebrow">{e(x['contact_eyebrow'])}</span><h2 id="contact-title">{e(x['contact_title'])}</h2><p>{e(x['contact_intro'])}</p><button class="v4-contact-quote nl-open-estimate" type="button">{e(x['contact_quote'])}<span aria-hidden="true">+</span></button></div><div class="v4-contact-direct"><div class="v4-contact-photo"><img src="/assets/case_house/Title.jpeg" width="1200" height="1600" alt="" loading="lazy" decoding="async"></div><a href="tel:+34664791777"><small>{e(x['contact_call'])}</small><strong>+34 664 791 777</strong></a><a href="mailto:nivellux.slu@gmail.com"><small>{e(x['contact_email'])}</small><strong>nivellux.slu@gmail.com</strong></a></div></div></section>
</main><footer class="v4-footer"><div class="v4-wrap"><div class="v4-footer-top"><div class="v4-footer-brand"><a href="/{lang}/" aria-label="NIVELLUX">{wordmark()}</a><p>{e(x['footer_desc'])}</p></div><nav aria-label="Footer navigation"><strong>{e(x['footer_nav'])}</strong>{nav_items(d)}<a href="#faq">{e(d['faq'])}</a><a href="/{lang}/blog/">{e(d['journal'])}</a></nav><div class="v4-footer-contact"><strong>{e(x['footer_contacts'])}</strong><a href="tel:+34664791777">+34 664 791 777</a><a href="mailto:nivellux.slu@gmail.com">nivellux.slu@gmail.com</a><span>Valencia, {'Spain' if lang == 'en' else 'España'}</span></div><div class="v4-footer-languages"><strong>{e(x['footer_lang'])}</strong>{langs(lang)}</div></div><div class="v4-footer-bottom"><span>© 2026 NIVELLUX OBRAS S.L. · NIF B24746745</span><a href="/{lang}/privacy/">{e(d['privacy'])}</a><span>{e(d['rights'])}</span></div></div></footer>
</div>
'''

def english_home_template(source):
    head = source.split('<body', 1)[0].replace('<html lang="ru">', '<html lang="en">')
    title = 'Home and commercial renovations in Valencia | NIVELLUX'
    description = 'Nivellux renovates apartments, houses and commercial spaces in Valencia. Explore completed projects and request an estimate for your renovation.'
    head = re.sub(r'<title>.*?</title>', f'<title>{title}</title>', head)
    head = re.sub(r'(<meta (?:name|property)="(?:description|og:description|twitter:description)" content=")[^"]+', rf'\g<1>{description}', head)
    head = re.sub(r'(<meta (?:name|property)="(?:og:title|twitter:title)" content=")[^"]+', rf'\g<1>{title}', head)
    head = re.sub(r'(<link rel="canonical" href="|<meta property="og:url" content=")https://nivellux.com/ru/', rf'\g<1>{SITE}/en/', head)
    head = head.replace('"ru_RU"', '"en_GB"')
    head = head.replace('/ru/#webpage', '/en/#webpage').replace('"url":"https://nivellux.com/ru/"', '"url":"https://nivellux.com/en/"').replace('"inLanguage":"ru"', '"inLanguage":"en"')
    head = re.sub(r'^\s*<!--.*?-->\n', '\n', head, flags=re.M)
    head = re.sub(r', +// [^\n]+', ',', head)

    estimate = source[source.index('    <div id="estimate-modal"'):source.index('    <div id="design-modal"')]
    fields = r'(<(?P<tag>h3|p|span|h4|button)\b[^>]*data-i18n="(?P<key>[^"]+)"[^>]*>).*?(</(?P=tag)>)'
    estimate = re.sub(fields, lambda m: m[1] + e(UI[m['key']]) + m[4], estimate, flags=re.S)
    estimate = estimate.replace('>До 50<', '>Up to 50<').replace('placeholder="Имя"', 'placeholder="Full name"')
    config = re.search(r'<script>window.NIVELLUX_LEADS_API_URL.*?</script>', source)[0]
    tail = estimate + f"""    <script>window.NIVELLUX_EN_TRANSLATIONS = {json.dumps(UI, ensure_ascii=False)};</script>
    {config}
    <script src="/script.js?v=1.8" defer></script>
</body>
</html>
"""
    return head, tail


for lang, data in copy.items():
    paths = [root / lang / 'index.html']
    if lang == 'ru':
        paths.append(root / 'index.html')
    for path in paths:
        if lang == 'en':
            head, tail = english_home_template((root / 'ru/index.html').read_text())
        else:
            head, rest = path.read_text().split('<body', 1)
            tail = rest[rest.index('    <div id="privacy-modal"'):]
        tail = re.sub(r'<div id="estimate-picker" hidden><!-- estimate-picker -->.*?<!-- /estimate-picker -->\n\s*</div>\n\s*', '', tail, flags=re.S)
        marker = '<div id="estimate-form-container">'
        picker = '<div id="estimate-picker" hidden><!-- estimate-picker -->' + estimate_picker(lang) + '<!-- /estimate-picker -->\n            </div>'
        tail = tail.replace(marker, picker + '\n            ' + marker, 1)
        tail = re.sub(r'^.*(?:photo-1581094288338-2314dddb7ece|photo-1618221195710-dd6b41faaea6|photo-1558002038-1055907df827).*\n', '', tail, flags=re.M)
        tail = re.sub(r'/script\.js\?v=[0-9.]+', '/script.js?v=1.8', tail)
        head = re.sub(r'^    <link rel="alternate"[^\n]*\n', '', head, flags=re.M)
        head = re.sub(r'(^    <link rel="canonical"[^\n]*\n)', lambda m: m[1] + '    ' + alternates(home_paths).replace('\n', '\n    ') + '\n', head, flags=re.M)
        head = re.sub(r'"inLanguage":\[[^]]+\]', '"inLanguage":' + json.dumps(LANGUAGES, separators=(',', ':')), head)
        head = re.sub(r'^    <link rel="stylesheet" href="/site-(?:rhythm|warm|v4|header)\.css\?v=[0-9]+">\n', '', head, flags=re.M)
        styles = ['/styles.css?v=3', '/site-v4.css?v=10', '/site-warm.css?v=2', '/site-rhythm.css?v=1']
        style_tags = '\n    '.join(f'<link rel="stylesheet" href="{href}">' for href in styles)
        head = head.replace('<link rel="stylesheet" href="/styles.css?v=3">', style_tags + '\n    ' + HEADER_STYLE)
        head = head.replace('family=Inter:wght@400;500;600;700', 'family=Manrope:wght@400;500;600;700;800')
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(head + '<body class="v4-body">\n' + body(lang, data) + tail)

build_details(root)
build_secondary(root)
