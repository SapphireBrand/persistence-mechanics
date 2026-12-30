const forestLesson = {
  en: {
    overview: [
      'A fire opens the canopy and kills many mature trees. In a forest adapted to periodic fire, a new generation can still take root. Some trees leave viable seeds, some survive in patches and send seeds into the burn, and some species resprout from living roots. The first test is whether enough young trees establish to begin rebuilding tree cover.',
      'Those young trees start the recovery. Over time, some will produce seeds of their own and help replenish the forest’s reserve for another fire. What survives the first fire helps determine whether the forest can recover from the next one.',
    ],
    application: [
      'Compare two sites in the same burn using illustrative values. One is near surviving seed trees and the other is deep in a patch where most trees died. Then change the growing season. Can plenty of seeds make up for a dry season? Can a moist season make up for few seeds?',
      'In Greater Yellowstone, researchers found much lower initial lodgepole pine recruitment in young forests that burned again after a short interval than after the preceding fires. Their results point to depleted seed supplies as an explanation. A second fire can arrive when a stand already looks green and still has little seed reserve of its own.',
    ],
    formal: [
      'For a seed-recruiting patch, let S be the number of viable seeds available in a fixed observation area during a recruitment window. Let p be the fraction expected to germinate and survive through that window. The expected number of established recruits is E = S × p. Comparing E with a chosen target N gives an expected establishment Margin M = E − N.',
      'In the exercise, the site near seed trees has S = 40 and the interior has S = 10. The moist and dry seasons use p = 0.50 and p = 0.15, respectively. The exercise asks for an expected count of at least N = 10. These are teaching values. The target represents one step toward recovering tree cover.',
      'The seed supply and the chance of establishment enter separately. A new fire can reduce S by removing seed sources before the young stand replenishes them. A dry season can reduce p even when seeds arrive. For species that resprout, the expected number of surviving sprouts can be added, counting each established individual once.',
      'This is a patch-scale expectation. It omits variation among years, how seeds are distributed across the burn, and later survival. Field data from western U.S. conifer forests found lower recruitment farther from the nearest seed source and where less live tree cover remained.',
    ],
    caption: 'The six pillars of forest regeneration',
    pillars: [
      'Living seeds and roots provide starting material. Rootable soil supports new growth.',
      'Inherited traits in seeds and roots shape when and how new growth starts.',
      'Seeds disperse and germinate. Species that can resprout use surviving roots.',
      'Moisture, shade, and competition filter which seedlings and sprouts establish.',
      'Regrowth uses water, nutrients, and energy to build roots, stems, and leaves.',
      'Surviving trees, viable seeds, and living roots leave several routes to recovery.',
    ],
    cycle: 'As the next generation matures, it can supply seeds or living roots for another round of regeneration.',
    site: 'Location in the burn',
    sites: ['Near surviving seed trees', 'Interior of the burn'],
    season: 'Growing season',
    seasons: ['Moist', 'Dry'],
    metrics: ['Viable seeds', 'Expected to establish', 'Illustrative target'],
    pass: 'The expected count meets the target.',
    fail: 'The expected count falls below the target.',
    reburnSource: 'Turner et al. · Short-interval fires in Greater Yellowstone',
    recruitmentSource: 'Davis et al. · Post-fire conifer regeneration in the western United States',
  },
  es: {
    overview: [
      'Un incendio abre el dosel y mata muchos árboles adultos. En un bosque adaptado a incendios periódicos, todavía puede arraigar una nueva generación. Algunos árboles dejan semillas viables, otros sobreviven en rodales y dispersan semillas hacia la zona quemada, y algunas especies rebrotan de raíces vivas. La primera prueba es si se establecen suficientes árboles jóvenes para empezar a recuperar la cubierta arbórea.',
      'Esos árboles jóvenes inician la recuperación. Con el tiempo, algunos producirán sus propias semillas y ayudarán a reponer la reserva del bosque para otro incendio. Lo que sobrevive al primer incendio influye en la capacidad del bosque para recuperarse del siguiente.',
    ],
    application: [
      'Compara dos sitios del mismo incendio con valores ilustrativos. Uno está cerca de árboles supervivientes que producen semillas y el otro está en el interior de una zona donde murieron casi todos los árboles. Cambia luego las condiciones de la temporada de crecimiento. ¿Compensan muchas semillas una temporada seca? ¿Compensa la humedad la escasez de semillas?',
      'En la región del Gran Yellowstone, se observó que en bosques jóvenes de pino contorta que volvieron a arder al cabo de poco tiempo se establecieron inicialmente muchos menos pinos que tras los incendios anteriores. Los resultados apuntan al agotamiento de la reserva de semillas. Un segundo incendio puede llegar cuando el bosque ya se ve verde pero todavía tiene pocas semillas propias.',
    ],
    formal: [
      'En una parcela que se regenera por semillas, sea S el número de semillas viables disponibles en un área fija durante el periodo de establecimiento. Sea p la fracción que se espera que germine y sobreviva durante ese periodo. El número esperado de plantas establecidas es E = S × p. Si lo comparamos con una meta N, obtenemos un Margen esperado de establecimiento M = E − N.',
      'En el ejercicio, el sitio cercano a los árboles semilleros tiene S = 40 y el interior tiene S = 10. Las temporadas húmeda y seca tienen p = 0,50 y p = 0,15, respectivamente. La meta es que el número esperado alcance al menos N = 10. Son valores didácticos. La meta representa un paso hacia la recuperación de la cubierta arbórea.',
      'La disponibilidad de semillas y la probabilidad de establecimiento se incorporan por separado. Un nuevo incendio puede reducir S si elimina fuentes de semillas antes de que el bosque joven las reponga. Una temporada seca puede reducir p aunque lleguen semillas. Para las especies que rebrotan, se puede sumar el número esperado de rebrotes supervivientes, contando cada individuo establecido una sola vez.',
      'Esta expectativa corresponde a una parcela. Omite la variación entre años, la distribución espacial de las semillas y la supervivencia posterior. En bosques de coníferas del oeste de Estados Unidos se observó menor establecimiento a mayor distancia de la fuente de semillas más cercana y donde quedaba menos cubierta arbórea viva.',
    ],
    caption: 'Los seis pilares de la regeneración forestal',
    pillars: [
      'Las semillas y raíces vivas aportan el material inicial. El suelo donde pueden arraigar sostiene el crecimiento.',
      'Los rasgos heredados de semillas y raíces influyen en cuándo y cómo comienza el crecimiento.',
      'Las semillas se dispersan y germinan. Las especies capaces de rebrotar usan las raíces supervivientes.',
      'La humedad, la sombra y la competencia condicionan qué plántulas y rebrotes se establecen.',
      'El crecimiento consume agua, nutrientes y energía para formar raíces, tallos y hojas.',
      'Los árboles supervivientes, las semillas viables y las raíces vivas ofrecen varias vías de recuperación.',
    ],
    cycle: 'Al madurar, la siguiente generación puede aportar semillas o raíces vivas para otro ciclo de regeneración.',
    site: 'Ubicación en la zona quemada',
    sites: ['Cerca de árboles semilleros supervivientes', 'Interior de la zona quemada'],
    season: 'Temporada de crecimiento',
    seasons: ['Húmeda', 'Seca'],
    metrics: ['Semillas viables', 'Establecimiento esperado', 'Meta ilustrativa'],
    pass: 'El número esperado alcanza la meta.',
    fail: 'El número esperado queda por debajo de la meta.',
    reburnSource: 'Turner et al. · Incendios de intervalo corto en el Gran Yellowstone',
    recruitmentSource: 'Davis et al. · Regeneración de coníferas tras incendios en el oeste de Estados Unidos',
  },
  ar: {
    overview: [
      'يفتح الحريق فجوات في ظلّ الأشجار ويقتل كثيرًا من الأشجار البالغة. وفي غابة متكيّفة مع حرائق دورية، يظلّ بإمكان جيل جديد أن يتجذّر. تخلّف بعض الأشجار بذورًا قابلة للإنبات، وتبقى أشجار أخرى في بقع ناجية وتنشر بذورها في المنطقة المحترقة، وتنبت بعض الأنواع من جديد من جذور حيّة. والاختبار الأول هو أن يترسّخ عدد كافٍ من الأشجار الفتيّة ليبدأ استعادة الغطاء الشجري.',
      'تبدأ استعادة الغابة بهذه الأشجار الفتيّة. ومع الوقت، يُنتج بعضها بذوره ويساهم في تجديد احتياطي الغابة قبل حريق آخر. وما ينجو من الحريق الأول يؤثّر في قدرة الغابة على التعافي من الحريق التالي.',
    ],
    application: [
      'قارن موقعين في منطقة الحريق نفسها باستخدام قيم توضيحية. أحدهما قريب من الأشجار الناجية المنتجة للبذور، والآخر في عمق بقعة ماتت فيها معظم الأشجار. ثم غيّر ظروف موسم النموّ. هل تعوّض وفرة البذور موسمًا جافًّا؟ وهل يعوّض الموسم الرطب قلّة البذور؟',
      'في منطقة يلوستون الكبرى، وجد الباحثون أنّ عدد أشجار الصنوبر الملتفّ التي ترسّخت في البداية كان أقلّ بكثير في الغابات الفتيّة التي احترقت مجدّدًا بعد فترة قصيرة مقارنةً بالحرائق السابقة. وتشير نتائجهم إلى نقص مخزون البذور. فقد يأتي الحريق الثاني بعد عودة الاخضرار وقبل أن تكوّن الأشجار الفتيّة احتياطيًّا كافيًا من بذورها.',
    ],
    formal: [
      'في بقعة تتجدّد بالبذور، ليكن S عدد البذور القابلة للإنبات في مساحة ثابتة خلال فترة الاستقرار. ولتكن p النسبة المتوقّع أن تنبت وتبقى حيّة حتى نهاية الفترة. العدد المتوقّع للنباتات التي تترسّخ هو \u2066E = S × p\u2069. وبمقارنته بهدف N نحصل على الهامش المتوقّع للاستقرار \u2066M = E − N\u2069.',
      'في التمرين، يكون \u2066S = 40\u2069 قرب الأشجار المنتجة للبذور و\u2066S = 10\u2069 في الداخل. وفي الموسم الرطب يكون \u2066p = 0.50\u2069، وفي الجافّ \u2066p = 0.15\u2069. والهدف بلوغ عدد متوقّع لا يقلّ عن \u2066N = 10\u2069. هذه قيم تعليمية، والهدف يمثّل خطوة على طريق استعادة الغطاء الشجري.',
      'يدخل عدد البذور المتاحة واحتمال ترسّخها في الحساب كلٌّ على حدة. يمكن لحريق جديد أن يخفض S بإزالة مصادر البذور قبل أن تجدّدها الأشجار الفتيّة. ويمكن لموسم جافّ أن يخفض p حتى عند وصول البذور. وفي الأنواع القادرة على إعادة الإنبات، يمكن إضافة العدد المتوقّع للبراعم الناجية مع عدّ كلّ نبتة مستقرّة مرّة واحدة.',
      'هذا التوقّع يخصّ بقعة واحدة. فهو يغفل التغيّر بين الأعوام وتوزّع البذور داخل المنطقة المحترقة وبقاء النباتات في المراحل اللاحقة. وأظهرت بيانات ميدانية من غابات الصنوبريات في غرب الولايات المتحدة تراجع التجدّد كلّما زادت المسافة إلى أقرب مصدر للبذور وقلّ الغطاء الشجري الحيّ المتبقّي.',
    ],
    caption: 'الركائز الستّ لتجدّد الغابة',
    pillars: [
      'توفّر البذور والجذور الحيّة مادّة البداية. وتدعم التربة القابلة للتجذّر النموّ.',
      'تؤثّر الصفات الموروثة في البذور والجذور في توقيت بدء النموّ وكيفيّته.',
      'تنتشر البذور وتنبت. وتُخرج الأنواع القادرة على التبرعم نموًّا جديدًا من الجذور الناجية.',
      'تحدّد الرطوبة والظلّ والمنافسة أيّ الشتلات والبراعم تستطيع الترسّخ.',
      'يستهلك النموّ الماء والمغذّيات والطاقة لبناء الجذور والسيقان والأوراق.',
      'توفّر الأشجار الناجية والبذور القابلة للإنبات والجذور الحيّة عدّة مسارات للتعافي.',
    ],
    cycle: 'عندما ينضج الجيل التالي، يستطيع توفير بذور أو جذور حيّة لجولة أخرى من التجدّد.',
    site: 'الموقع داخل المنطقة المحترقة',
    sites: ['قرب الأشجار الناجية المنتجة للبذور', 'عمق المنطقة المحترقة'],
    season: 'موسم النموّ',
    seasons: ['رطب', 'جافّ'],
    metrics: ['البذور القابلة للإنبات', 'العدد المتوقّع أن يترسّخ', 'الهدف التوضيحي'],
    pass: 'يبلغ العدد المتوقّع الهدف.',
    fail: 'يقلّ العدد المتوقّع عن الهدف.',
    reburnSource: 'تيرنر وزملاؤها · الحرائق المتقاربة في منطقة يلوستون الكبرى',
    recruitmentSource: 'ديفيس وزملاؤها · تجدّد الصنوبريات بعد الحرائق في غرب الولايات المتحدة',
  },
};

for (const [language, {overview, application, formal}] of Object.entries(forestLesson)) {
  locales[language].content ??= {};
  locales[language].content.forest = {overview, application, formal};
}

function createForestFigure(language, depth) {
  const lesson = forestLesson[language];
  const make = (tag, text = '') => Object.assign(document.createElement(tag), {textContent: text});

  if (depth === 'overview') {
    const figure = make('figure');
    figure.className = 'lesson-loop-figure';
    const pathways = make('dl');
    pathways.className = 'lesson-loop';
    const resources = make('dl');
    resources.className = 'lesson-loop-support';
    lesson.pillars.forEach((description, index) => {
      const card = make('div');
      card.append(make('dt', pillarGlossary[language][index]), make('dd', description));
      (index < 4 ? pathways : resources).append(card);
    });
    const cycle = make('p', lesson.cycle);
    cycle.className = 'lesson-loop-feedback';
    figure.append(make('figcaption', lesson.caption), pathways, cycle, resources);
    return figure;
  }

  const section = make('div');
  const citation = make('p');
  if (depth === 'formal') {
    citation.append(link(lesson.recruitmentSource, 'https://pmc.ncbi.nlm.nih.gov/articles/PMC10089158/'));
    return citation;
  }

  section.className = 'lesson-comparison forest-comparison';
  const format = new Intl.NumberFormat(language).format;
  const seedSources = [40, 10];
  const establishmentFractions = [0.5, 0.15];
  const target = 10;
  const controls = make('div');
  controls.className = 'forest-controls';
  const [site, season] = [[lesson.site, lesson.sites], [lesson.season, lesson.seasons]].map(([text, options]) => {
    const label = make('label', text);
    const select = make('select');
    options.forEach((option, index) => select.append(new Option(option, String(index))));
    label.append(select);
    controls.append(label);
    return select;
  });
  const summary = make('div');
  summary.setAttribute('aria-live', 'polite');
  summary.setAttribute('aria-atomic', 'true');
  const metrics = make('dl');
  metrics.className = 'lesson-loop-support';
  const values = lesson.metrics.map(text => {
    const card = make('div');
    const value = make('bdi');
    const cell = make('dd');
    cell.append(value);
    card.append(make('dt', text), cell);
    metrics.append(card);
    return value;
  });
  values[2].textContent = format(target);
  const outcome = make('strong');
  const plot = make('div');
  plot.className = 'forest-establishment';
  plot.setAttribute('aria-hidden', 'true');
  const bar = make('div');
  const marker = make('div');
  marker.className = 'forest-establishment-target';
  const maximum = Math.max(...seedSources) * Math.max(...establishmentFractions);
  marker.style.insetInlineStart = target / maximum * 100 + '%';
  plot.append(bar, marker);
  summary.append(metrics, plot, outcome);

  function update() {
    const seeds = seedSources[site.selectedIndex];
    const established = seeds * establishmentFractions[season.selectedIndex];
    values[0].textContent = format(seeds);
    values[1].textContent = format(established);
    bar.style.inlineSize = established / maximum * 100 + '%';
    const passed = established >= target;
    summary.dataset.result = passed ? 'pass' : 'fail';
    outcome.textContent = passed ? lesson.pass : lesson.fail;
  }

  site.addEventListener('change', update);
  season.addEventListener('change', update);
  update();
  citation.append(link(lesson.reburnSource, 'https://pmc.ncbi.nlm.nih.gov/articles/PMC6561258/'));
  section.append(controls, summary, citation);
  return section;
}
