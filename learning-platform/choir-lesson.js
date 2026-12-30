const choirLesson = {
  en: {
    overview: [
      'The altos come in one beat early. The other sections hold their parts, and the conductor keeps the beat. The altos cut the early note short, take their cue, and rejoin at the intended entrance. The error is audible, but the performance carries on.',
      'What persists is the choir’s shared tempo and place in the score. Different sections can sing different notes, breathe at different times, and still know where they are in the same piece. The conductor and the parts that stay on track give a section that slips something to come back to.',
    ],
    application: [
      'The altos enter early again. Predict what changes if the other sections follow them this time. In both cases, the conductor keeps the intended beat.',
      'Try it in rehearsal. Have the other sections hold their parts through a deliberately early alto entrance, then agree on a gesture for rejoining at the next clear entry. The rehearsal gives singers a chance to practice hearing a stray entrance without abandoning their own count.',
    ],
    formal: [
      'Let xᵢ be section i’s timing error, in beats, against an intended place in the score. An early entrance has xᵢ < 0. Compare each part to its own written timing, so an intentional stagger between parts gives zero error when each section is on cue.',
      'A toy feedback model treats each cue as a chance to correct a fraction g of a section’s timing error relative to its references. Give the conductor’s on-score cue weight w and the audible ensemble mean x̄ weight 1 − w, with both g and w between 0 and 1. The next error is xᵢ′ = (1 − g)xᵢ + g(1 − w)x̄.',
      'With the same weights for all sections, the difference between any two errors shrinks by the factor 1 − g on each cue. The mean error shrinks by the factor 1 − gw. When w = 0, the sections can converge while the mean stays off score. A clear cue anchored to the score lets the ensemble correct the shared error as well as the differences among sections.',
      'The recovery Margin is the time and the usable cues available before the next entrance that needs to land together. The model treats correction as a change in timing and omits breathing, reaction delays, and the decision to cut an early note short. A singing-duo experiment measured note onsets and found more precise first-note coordination with visual contact. The equation here is an illustrative model of the choir case.',
    ],
    caption: 'How the choir finds its place again',
    pillars: [
      'Singers carry their parts and provide audible timing references.',
      'The score and the running count tell singers where they are and when to enter.',
      'Singers interpret the conductor’s gestures and listen to the other sections.',
      'The conductor holds the beat. The altos decide to cut off, wait, and re-enter.',
      'Correcting the entrance takes attention, a breath, and time to re-enter.',
      'Parts that hold the beat and a clear upcoming cue give the altos room to recover.',
    ],
    feedback: 'Once the altos rejoin, their voices become part of the timing reference the choir hears.',
    choice: 'What do the other sections do?',
    options: ['Hold their parts', 'Follow the altos'],
    captionTiming: 'Where each group is after the early entrance',
    group: 'Group',
    timing: 'Timing against the score',
    groups: ['Conductor', 'Altos', 'Other sections'],
    positions: ['On the intended beat', 'One beat early'],
    outcomes: [
      'The altos can hear where the choir is and see the conductor’s cue. They have two references for finding their way back.',
      'The voices agree with each other a beat early. The conductor still gives an independent reference, but the audible reference for the intended beat is gone.',
    ],
    source: 'D’Amario, Daffern, and Bailes · Study of visual contact and timing in singing duos',
  },
  es: {
    overview: [
      'Las contraltos entran un tiempo antes. Las demás cuerdas mantienen sus partes y la persona que dirige sostiene el pulso. Las contraltos cortan la nota adelantada, esperan la señal y se reincorporan en la entrada prevista. El error se oye, pero la interpretación continúa.',
      'Lo que persiste es el tempo compartido y la ubicación del coro en la partitura. Las cuerdas pueden cantar notas distintas y respirar en momentos diferentes sin perder su lugar en la misma pieza. La dirección y las cuerdas que mantienen el pulso dan una referencia a quien se desvía.',
    ],
    application: [
      'Las contraltos vuelven a entrar antes de tiempo. Predice qué cambia si las demás cuerdas las siguen esta vez. En ambos casos, la dirección mantiene el pulso previsto.',
      'Pruébalo en un ensayo. Pide a las demás cuerdas que mantengan sus partes cuando las contraltos se adelanten a propósito. Acuerden un gesto para reincorporarse en la siguiente entrada clara. Así se practica cómo oír una entrada adelantada sin perder la cuenta propia.',
    ],
    formal: [
      'Sea xᵢ el error de tiempo de la cuerda i, medido en pulsos respecto al punto previsto en la partitura. Una entrada adelantada tiene xᵢ < 0. Cada parte se compara con su propio tiempo escrito. Si las entradas están escalonadas a propósito, el error es cero cuando cada cuerda entra en el momento previsto.',
      'En un modelo sencillo de realimentación, cada señal permite corregir una fracción g de la desviación de la cuerda respecto a sus referencias. La señal de la dirección, ajustada al pulso de la partitura, tiene peso w y el promedio audible x̄ tiene peso 1 − w. Tanto g como w están entre 0 y 1. El nuevo error es xᵢ′ = (1 − g)xᵢ + g(1 − w)x̄.',
      'Con los mismos pesos para todas las cuerdas, la diferencia entre dos errores se reduce por un factor 1 − g con cada señal. El error medio se reduce por un factor 1 − gw. Con w = 0, las cuerdas pueden sincronizarse entre sí mientras el promedio sigue desfasado respecto a la partitura. Una señal clara vinculada a la partitura permite corregir también el desfase compartido.',
      'El Margen de recuperación consiste en el tiempo y las señales utilizables antes de la próxima entrada que deba coincidir. El modelo representa la corrección como un ajuste temporal y omite la respiración, los tiempos de reacción y la decisión de cortar una nota adelantada. Un experimento con dúos de canto midió el inicio de las notas y observó mayor precisión en la primera nota cuando había contacto visual. La ecuación es un modelo ilustrativo de este caso.',
    ],
    caption: 'Cómo recupera el coro su lugar en la partitura',
    pillars: [
      'Las voces sostienen sus partes y aportan referencias audibles del pulso.',
      'La partitura y la cuenta de los pulsos indican dónde están y cuándo deben entrar.',
      'Las voces interpretan los gestos de la dirección y escuchan a las demás cuerdas.',
      'La dirección sostiene el pulso. Las contraltos deciden cortar, esperar y reincorporarse.',
      'Corregir la entrada requiere atención, una respiración y tiempo para reincorporarse.',
      'Las cuerdas que mantienen el pulso y una próxima señal clara dan margen para recuperarse.',
    ],
    feedback: 'Al reincorporarse, las contraltos vuelven a formar parte de la referencia rítmica que escucha el coro.',
    choice: '¿Qué hacen las demás cuerdas?',
    options: ['Mantienen sus partes', 'Siguen a las contraltos'],
    captionTiming: 'Ubicación de cada grupo tras la entrada adelantada',
    group: 'Grupo',
    timing: 'Tiempo respecto a la partitura',
    groups: ['Dirección', 'Contraltos', 'Demás cuerdas'],
    positions: ['En el pulso previsto', 'Un pulso antes'],
    outcomes: [
      'Las contraltos pueden oír dónde va el coro y ver la señal de la dirección. Tienen dos referencias para reincorporarse.',
      'Las voces coinciden entre sí un pulso antes. La dirección conserva una referencia independiente, pero se pierde la referencia audible del pulso previsto.',
    ],
    source: 'D’Amario, Daffern y Bailes · Estudio del contacto visual y la coordinación temporal en dúos de canto',
  },
  ar: {
    overview: [
      'يدخل قسم الألتو قبل موعده بنبضة واحدة. تواصل الأقسام الأخرى أداء أجزائها ويحافظ قائد الجوقة على النبض. يقطع قسم الألتو النغمة التي بدأها مبكرًا، وينتظر الإشارة، ثم يعود عند موعد الدخول المحدّد. يُسمَع الخطأ، لكنّ الأداء يستمرّ.',
      'ما يستمرّ هو السرعة المشتركة وموضع الجوقة في المدوّنة الموسيقية. تستطيع الأقسام غناء نغمات مختلفة والتنفس في أوقات مختلفة مع متابعة الموضع نفسه في القطعة. ويمنح القائد والأقسام التي تحافظ على النبض مرجعًا يعود إليه القسم الذي اختلّ توقيته.',
    ],
    application: [
      'يدخل قسم الألتو مبكرًا مرةً أخرى. توقّع ما الذي يتغيّر إن تبعته الأقسام الأخرى هذه المرة. في الحالتين يحافظ قائد الجوقة على النبض المقصود.',
      'جرّب ذلك في البروفة. اطلب من الأقسام الأخرى أن تواصل أداء أجزائها عندما يتعمّد قسم الألتو الدخول مبكرًا. اتفقوا على إشارة للعودة عند أول دخول واضح تالٍ. هكذا يتمرّن المغنّون على سماع دخول مبكر مع مواصلة عدّ النبضات.',
    ],
    formal: [
      'ليكن xᵢ خطأ توقيت القسم i، مقيسًا بالنبضات بالنسبة إلى موضعه المقصود في المدوّنة. إذا دخل مبكرًا فإن \u2066xᵢ < 0\u2069. نقارن كلّ قسم بتوقيته المكتوب، ولذلك يكون الخطأ صفرًا في الدخول المتدرّج المقصود حين يدخل كلّ قسم في موعده.',
      'في نموذج مبسّط للتغذية الراجعة، تتيح كلّ إشارة تصحيح نسبة g من انحراف توقيت القسم عن مراجعه. نعطي إشارة القائد المتوافقة مع المدوّنة وزنًا w، ونعطي المتوسّط المسموع x̄ وزنًا \u20661 − w\u2069. يقع كلّ من g وw بين صفر وواحد. يصبح الخطأ بعد الإشارة \u2066xᵢ′ = (1 − g)xᵢ + g(1 − w)x̄\u2069.',
      'عند تساوي الأوزان بين الأقسام، يتقلّص الفرق بين خطأَي أيّ قسمين بمعامل \u20661 − g\u2069 عند كلّ إشارة. ويتقلّص متوسّط الخطأ بمعامل \u20661 − gw\u2069. عندما يكون \u2066w = 0\u2069، يمكن أن تتزامن الأقسام فيما يبقى المتوسّط منحرفًا عن المدوّنة. وتتيح إشارة واضحة مرتبطة بالمدوّنة تصحيح الانحراف المشترك أيضًا.',
      'هامش التعافي هو الوقت والإشارات القابلة للاستخدام قبل الدخول التالي الذي ينبغي أن تتزامن فيه الأقسام. يمثّل النموذج التصحيح بتعديل التوقيت، ويغفل التنفّس وتأخير الاستجابة وقرار قطع نغمة مبكرة. في تجربة على ثنائيات غنائية، قاس الباحثون بدايات النغمات ووجدوا أنّ تنسيق النغمة الأولى كان أدقّ مع التواصل البصري. والمعادلة هنا نموذج توضيحي لحالة الجوقة.',
    ],
    caption: 'كيف تستعيد الجوقة موضعها في المدوّنة',
    pillars: [
      'يؤدّي المغنّون أجزاءهم ويوفّرون مراجع مسموعة للتوقيت.',
      'تبيّن المدوّنة وعدّ النبضات للمغنّين موضعهم وموعد دخولهم.',
      'يفسّر المغنّون إشارات القائد ويستمعون إلى الأقسام الأخرى.',
      'يحافظ القائد على النبض، ويقرّر قسم الألتو قطع النغمة والانتظار ثم العودة.',
      'يتطلّب تصحيح الدخول انتباهًا ونَفَسًا ووقتًا للعودة.',
      'تتيح الأقسام التي تثبت على النبض والإشارة الواضحة التالية مجالًا للتعافي.',
    ],
    feedback: 'حين يعود قسم الألتو، تصبح أصواته مجدّدًا جزءًا من مرجع التوقيت الذي تسمعه الجوقة.',
    choice: 'ماذا تفعل الأقسام الأخرى؟',
    options: ['تواصل أداء أجزائها', 'تتبع قسم الألتو'],
    captionTiming: 'موضع كل مجموعة بعد الدخول المبكر',
    group: 'المجموعة',
    timing: 'التوقيت بالنسبة إلى المدوّنة',
    groups: ['قائد الجوقة', 'قسم الألتو', 'الأقسام الأخرى'],
    positions: ['على النبضة المقصودة', 'قبل الموعد بنبضة واحدة'],
    outcomes: [
      'يسمع قسم الألتو أين وصلت الجوقة ويرى إشارة القائد. وهكذا يملك مرجعين للعودة.',
      'تتوافق الأصوات فيما بينها قبل الموعد بنبضة واحدة. وتظلّ إشارة القائد مرجعًا مستقلًّا، لكنّ المرجع المسموع للنبضة المقصودة يختفي.',
    ],
    source: 'داماريو ودافيرن وبايلز · دراسة التواصل البصري والتوقيت في الثنائيات الغنائية',
  },
};

for (const [language, {overview, application, formal}] of Object.entries(choirLesson)) {
  locales[language].content ??= {};
  locales[language].content.choir = {overview, application, formal};
}

function createChoirFigure(language, depth) {
  const lesson = choirLesson[language];
  const make = (tag, text = '') => Object.assign(document.createElement(tag), {textContent: text});
  if (depth === 'overview') {
    const figure = make('figure');
    figure.className = 'lesson-loop-figure';
    const loop = make('dl');
    loop.className = 'lesson-loop';
    const support = make('dl');
    support.className = 'lesson-loop-support';
    for (const index of [0, 2, 1, 3, 4, 5]) {
      const card = make('div');
      card.append(make('dt', pillarGlossary[language][index]), make('dd', lesson.pillars[index]));
      (index < 4 ? loop : support).append(card);
    }
    const feedback = make('p', lesson.feedback);
    feedback.className = 'lesson-loop-feedback';
    figure.append(make('figcaption', lesson.caption), loop, feedback, support);
    return figure;
  }

  if (depth === 'application') {
    const section = make('div');
    section.className = 'lesson-comparison choir-comparison';
    const label = make('label', lesson.choice);
    const select = make('select');
    lesson.options.forEach((option, index) => select.append(new Option(option, String(index))));
    label.append(select);

    const table = make('table');
    const headings = make('tr');
    for (const text of [lesson.group, lesson.timing]) {
      const heading = make('th', text);
      heading.scope = 'col';
      headings.append(heading);
    }
    const header = make('thead');
    header.append(headings);
    const body = make('tbody');
    const positions = lesson.groups.map((name, index) => {
      const row = make('tr');
      const group = make('th', name);
      group.scope = 'row';
      const position = make('td', lesson.positions[index === 1 ? 1 : 0]);
      row.append(group, position);
      body.append(row);
      return position;
    });
    table.append(make('caption', lesson.captionTiming), header, body);

    const outcome = make('p');
    outcome.setAttribute('aria-live', 'polite');
    function showResponse() {
      const index = select.selectedIndex;
      positions[2].textContent = lesson.positions[index];
      outcome.textContent = lesson.outcomes[index];
    }
    select.addEventListener('change', showResponse);
    showResponse();
    section.append(label, table, outcome);
    return section;
  }

  const citation = make('p');
  citation.append(link(lesson.source, 'https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2018.01208/full'));
  return citation;
}
