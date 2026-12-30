const solarSpeedGains = [0, 0.2, 0.6];
const solarEscapeSpeed = Math.SQRT2;

const solarLesson = {
  en: {
    overview: [
      'The eight major planets keep moving around the Sun. For this lesson, the solar system persists over a chosen interval if the planets remain distinct and bound, without a collision or escape. Their positions change continually, and an orbit can change shape while the arrangement still meets that criterion.',
      'Consider the Earth–Moon system inside the solar system. At its boundary, the Sun and other planets act through gravity. From the solar system boundary, those influences are internal exchanges. A passing body can perturb the arrangement from outside.',
      'We began the scale series with helium, where the nucleus could persist after the atom lost its neutrality. At this scale, an escaping planet could remain intact even as the original planetary arrangement loses a member. In both cases, the parts and the relationships that make them a whole can have different lifetimes.',
    ],
    application: [
      'Start a model planet on a circular orbit. Give it a single push in its direction of motion, at the same distance from the Sun. Choose a speed increase and see whether the planet stays bound in this simplified Sun–planet model.',
      'For this push, a change of orbit can leave the arrangement intact. Escape crosses the boundary of the persistence criterion even if the planet itself survives.',
    ],
    formal: [
      'Treat the Sun as fixed and the planet as a test body. At distance r and speed v, the orbital energy per unit planet mass is ε = v²/2 − GM/r, where G is the gravitational constant and M is the Sun’s mass. A circular orbit has v² = GM/r. The escape threshold is ε = 0, so escape speed at the same distance is √2 times the circular speed.',
      'For the escape transition, Margin is the energy gap −ε from a bound state to the threshold. Toll is the minimum orbital energy that must be added per unit mass to cross that gap. An undisturbed orbit spends no energy each revolution in this ideal model.',
      'This calculation isolates escape for two bodies. For the chosen interval in the full solar system, orbital exchanges and the possibility of close encounters or collisions matter as well. The six-pillar mapping below is a Persistence Mechanics interpretation of the orbital arrangement.',
    ],
    caption: 'Gravitational exchanges at two boundaries',
    input: 'Outside influence · Gravity from a passing body can perturb the orbits.',
    boundary: 'Solar system · Bound planetary arrangement',
    output: 'Possible output · An ejected planet can leave as an intact body.',
    units: [
      ['Sun', 'Supplies the dominant gravitational attraction.'],
      ['Earth and Moon', 'Remain a subsystem within the wider arrangement.'],
      ['Other planets', 'Perturb one another’s motion through gravity.'],
    ],
    internal: 'Inside the boundary, gravitational coupling can redistribute orbital energy and angular momentum among bodies.',
    choiceLabel: 'Speed change from the push',
    choices: ['No push', '20% faster', '60% faster'],
    speedLabel: 'Speed relative to circular speed',
    limitLabel: 'Escape threshold',
    outcomes: [
      'Bound. The planet stays on the original circular orbit.',
      'Bound. The planet moves onto a larger, elliptical orbit and still belongs to the arrangement.',
      'Unbound. The planet can leave the arrangement intact.',
    ],
    pillars: [
      'The Sun and planets supply the mass and gravitational interactions that support the bound arrangement.',
      'The bodies’ positions and velocities embody their orbital state. Together with their masses, they specify the state used to calculate its evolution.',
      'Gravitational coupling lets changes in one body’s motion affect others.',
      'Laws of motion constrain the possible changes. In the isolated model, total energy and angular momentum are conserved.',
      'Changing an orbit involves an exchange of energy or angular momentum. Escape from a bound orbit requires enough added energy to reach the unbound threshold.',
      'The distance to a specified failure threshold. The energy gap to escape is one example.',
    ],
    sources: ['NASA · Orbits and Kepler’s laws', 'JPL · Fundamentals of orbital mechanics'],
  },
  es: {
    overview: [
      'Los ocho planetas principales siguen moviéndose alrededor del Sol. En esta lección, el sistema solar perdura durante un intervalo dado si los planetas siguen siendo cuerpos distintos y ligados, sin colisiones ni escapes. Sus posiciones cambian continuamente, y una órbita puede cambiar de forma sin dejar de cumplir ese criterio.',
      'Considera el sistema Tierra–Luna dentro del sistema solar. En su límite, el Sol y los demás planetas actúan por gravedad. Desde el límite del sistema solar, esas influencias son intercambios internos. Un cuerpo que pasa cerca puede perturbar el conjunto desde fuera.',
      'Empezamos la serie con el helio, cuyo núcleo puede perdurar cuando el átomo pierde su neutralidad. A esta escala, un planeta que escapa puede quedar intacto aunque el conjunto original pierda un miembro. En ambos casos, las partes y las relaciones que las unen pueden tener duraciones distintas.',
    ],
    application: [
      'Empieza con un planeta modelo en una órbita circular. Dale un solo impulso en el sentido de su movimiento y a la misma distancia del Sol. Elige cuánto aumenta la velocidad y observa si sigue ligado en este modelo de dos cuerpos.',
      'Con este impulso, un cambio de órbita puede dejar intacto el conjunto. El escape cruza el límite de nuestro criterio aunque el planeta sobreviva.',
    ],
    formal: [
      'Trata el Sol como fijo y el planeta como un cuerpo de prueba. A una distancia r y con velocidad v, la energía orbital por unidad de masa del planeta es ε = v²/2 − GM/r, donde G es la constante gravitatoria y M es la masa del Sol. Una órbita circular cumple v² = GM/r. El umbral de escape es ε = 0, así que la velocidad de escape a la misma distancia es √2 veces la velocidad circular.',
      'Para el escape, el Margen es la diferencia de energía −ε entre el estado ligado y el umbral. El Coste es la energía orbital mínima que debe añadirse por unidad de masa para alcanzar ese umbral. En este modelo ideal, una órbita sin perturbaciones no gasta energía en cada vuelta.',
      'Este cálculo aísla el escape para dos cuerpos. En el sistema solar completo, durante el intervalo elegido también importan los intercambios orbitales y la posibilidad de encuentros cercanos o colisiones. Los seis pilares interpretan el conjunto orbital desde la Mecánica de la Persistencia.',
    ],
    caption: 'Intercambios gravitatorios en dos límites',
    input: 'Influencia externa · La gravedad de un cuerpo que pasa cerca puede alterar las órbitas.',
    boundary: 'Sistema solar · Conjunto de planetas ligados',
    output: 'Salida posible · Un planeta expulsado puede salir intacto.',
    units: [
      ['Sol', 'Ejerce la atracción gravitatoria dominante.'],
      ['Tierra y Luna', 'Forman un subsistema dentro del conjunto.'],
      ['Otros planetas', 'Perturban el movimiento de los demás por gravedad.'],
    ],
    internal: 'Dentro del límite, la interacción gravitatoria puede redistribuir la energía orbital y el momento angular entre los cuerpos.',
    choiceLabel: 'Cambio de velocidad por el impulso',
    choices: ['Sin impulso', 'Velocidad un 20 % mayor', 'Velocidad un 60 % mayor'],
    speedLabel: 'Velocidad respecto de la circular',
    limitLabel: 'Umbral de escape',
    outcomes: [
      'Ligado. El planeta sigue en la órbita circular original.',
      'Ligado. El planeta pasa a una órbita elíptica mayor y sigue en el conjunto.',
      'No ligado. El planeta puede salir intacto del conjunto.',
    ],
    pillars: [
      'El Sol y los planetas aportan la masa y las interacciones gravitatorias que sostienen el conjunto ligado.',
      'Las posiciones y velocidades representan el estado orbital. Junto con las masas, determinan el estado a partir del cual se calcula su evolución.',
      'La interacción gravitatoria hace que el movimiento de un cuerpo afecte a los demás.',
      'Las leyes del movimiento limitan los cambios posibles. En el modelo aislado se conservan la energía y el momento angular totales.',
      'Cambiar una órbita implica intercambiar energía o momento angular. Escapar requiere añadir suficiente energía para llegar al umbral.',
      'La distancia a un umbral de fallo especificado. La diferencia de energía hasta el escape es un ejemplo.',
    ],
    sources: ['NASA · Órbitas y leyes de Kepler', 'JPL · Fundamentos de mecánica orbital'],
  },
  ar: {
    overview: [
      'تواصل الكواكب الثمانية الرئيسية دورانها حول الشمس. في هذا الدرس، يستمر النظام الشمسي خلال فترة محدّدة إذا ظلّت الكواكب أجرامًا متميّزة ومرتبطة بالجاذبية من دون تصادم أو إفلات. تتغيّر مواقعها باستمرار، وقد يتغيّر شكل المدار مع بقاء هذا المعيار متحقّقًا.',
      'انظر إلى نظام الأرض والقمر داخل النظام الشمسي. تؤثّر الشمس والكواكب الأخرى عبر الجاذبية عند حدوده. ومن حدود النظام الشمسي تُعدّ هذه التأثيرات داخلية. وقد يؤثّر جرم عابر في ترتيب المدارات من الخارج.',
      'بدأنا سلسلة المقاييس بالهيليوم، حيث قد تبقى النواة بعد فقدان الذرّة تعادلها. وعند هذا المقياس قد يبقى الكوكب المفلت سليمًا بينما يفقد الترتيب الأصلي أحد أعضائه. وفي الحالتين قد تختلف مدة بقاء الأجزاء عن مدة بقاء العلاقات التي تجمعها.',
    ],
    application: [
      'ابدأ بكوكب نموذجي في مدار دائري. امنحه دفعة واحدة في اتجاه حركته وعلى المسافة نفسها من الشمس. اختر مقدار زيادة السرعة وانظر هل يبقى مرتبطًا في هذا النموذج المبسّط للشمس والكوكب.',
      'قد تغيّر الدفعة المدار مع استمرار الترتيب. أما الإفلات فيتجاوز الحدّ الذي اخترناه للاستمرار حتى إن ظلّ الكوكب سليمًا.',
    ],
    formal: [
      'نفترض أن الشمس ثابتة وأن الكوكب جرم اختباري. تتكوّن طاقته المدارية لكلّ وحدة كتلة من طاقة الحركة وطاقة وضع الجاذبية. وتبلغ عتبة الإفلات حين تصير الطاقة الكلّية صفرًا. وعند المسافة نفسها تساوي سرعة الإفلات السرعة الدائرية مضروبة في الجذر التربيعي لاثنين.',
      'الهامش هو فجوة الطاقة بين الحالة المرتبطة وعتبة الإفلات. والكلفة هي أقلّ طاقة مدارية تُضاف لكلّ وحدة كتلة لبلوغ العتبة. وفي هذا النموذج المثالي، لا يستهلك المدار غير المضطرب طاقةً في كلّ دورة.',
      'تعزل هذه الحسبة الإفلات في نموذج الجرمين. وفي النظام الشمسي الكامل، تؤثر أيضًا التبادلات المدارية واحتمالات الاقتراب أو التصادم خلال الفترة المختارة. وتفسّر الركائز الست الترتيب المداري من منظور ميكانيكا الاستمرار.',
    ],
    caption: 'التأثيرات الجاذبية عند حدّين',
    input: 'تأثير خارجي · قد تغيّر جاذبية جرم عابر المدارات.',
    boundary: 'النظام الشمسي · كواكب مرتبطة بالجاذبية',
    output: 'مخرج محتمل · قد يغادر كوكب مفلت وهو سليم.',
    units: [
      ['الشمس', 'مصدر الجذب الأقوى.'],
      ['الأرض والقمر', 'يشكّلان نظامًا فرعيًا داخل الترتيب الأكبر.'],
      ['الكواكب الأخرى', 'تؤثّر في حركة بعضها عبر الجاذبية.'],
    ],
    internal: 'يمكن للتفاعل الجاذبي داخل الحدود أن يعيد توزيع الطاقة المدارية والزخم الزاوي بين الأجرام.',
    choiceLabel: 'تغيّر السرعة بفعل الدفعة',
    choices: ['دون دفعة', 'أسرع بنسبة ٢٠٪', 'أسرع بنسبة ٦٠٪'],
    speedLabel: 'السرعة نسبةً إلى سرعة المدار الدائري',
    limitLabel: 'عتبة الإفلات',
    outcomes: [
      'مرتبط. يبقى الكوكب في مداره الدائري الأصلي.',
      'مرتبط. ينتقل الكوكب إلى مدار إهليلجي أكبر ويظلّ جزءًا من الترتيب.',
      'غير مرتبط. يمكن للكوكب مغادرة الترتيب وهو سليم.',
    ],
    pillars: [
      'توفّر الشمس والكواكب الكتلة والتفاعلات الجاذبية التي تدعم الترتيب المرتبط.',
      'تجسّد مواقع الأجرام وسرعاتها حالتها المدارية. وتحدّد مع كتلها الحالة التي تُستخدم لحساب تطوّرها.',
      'يتيح التفاعل الجاذبي لحركة جرم أن تؤثّر في حركة الأجرام الأخرى.',
      'تقيّد قوانين الحركة التغيّرات الممكنة. وفي النموذج المعزول تبقى الطاقة الكلّية والزخم الزاوي محفوظين.',
      'ينطوي تغيّر المدار على تبادل للطاقة أو الزخم الزاوي. ويتطلّب الإفلات إضافة ما يكفي من الطاقة لبلوغ العتبة.',
      'المسافة إلى عتبة فشل محدّدة. ومن أمثلتها فجوة الطاقة حتى الإفلات.',
    ],
    sources: ['ناسا · المدارات وقوانين كبلر', 'مختبر الدفع النفّاث · أساسيات الميكانيكا المدارية'],
  },
};

for (const [language, {overview, application, formal}] of Object.entries(solarLesson)) {
  locales[language].content ??= {};
  locales[language].content['solar-system'] = {overview, application, formal};
}

function createSolarSystemFigure(language, depth) {
  const lesson = solarLesson[language];
  const make = (tag, text = '') => Object.assign(document.createElement(tag), {textContent: text});
  const section = make(depth === 'overview' ? 'figure' : 'div');
  section.className = 'solar-figure';
  if (depth === 'overview') {
    const boundary = make('div');
    boundary.className = 'solar-boundary';
    const units = make('div');
    units.className = 'solar-units';
    for (const [name, role] of lesson.units) {
      const unit = make('div');
      unit.append(make('strong', name), make('span', role));
      units.append(unit);
    }
    boundary.append(make('strong', lesson.boundary), units, make('div', lesson.internal));
    section.append(make('figcaption', lesson.caption), make('div', lesson.input), boundary, make('div', lesson.output));
  } else if (depth === 'application') {
    section.classList.add('lesson-comparison');
    const label = make('label', lesson.choiceLabel);
    const select = make('select');
    lesson.choices.forEach((choice, index) => select.append(new Option(choice, String(index))));
    label.append(select);
    const result = make('div');
    result.setAttribute('aria-live', 'polite');
    result.setAttribute('aria-atomic', 'true');
    const speed = make('div');
    speed.className = 'solar-speed';
    const outcome = make('div');
    const format = new Intl.NumberFormat(language, {minimumFractionDigits: 2, maximumFractionDigits: 2}).format;
    function showOrbit() {
      const index = select.selectedIndex;
      const nextSpeed = 1 + solarSpeedGains[index];
      speed.replaceChildren(lesson.speedLabel + ' · ', make('bdi', format(nextSpeed) + '×'));
      outcome.textContent = lesson.outcomes[index];
    }
    select.addEventListener('change', showOrbit);
    showOrbit();
    const threshold = make('div');
    threshold.append(lesson.limitLabel + ' · ', make('bdi', '≈ ' + format(solarEscapeSpeed) + '×'));
    result.append(speed, threshold, outcome);
    section.append(label, result);
  } else {
    const pillars = make('dl');
    pillarGlossary[language].forEach((pillar, index) =>
      pillars.append(make('dt', pillar), make('dd', lesson.pillars[index])));
    section.append(pillars);
    [
      'https://science.nasa.gov/solar-system/orbits-and-keplers-laws/',
      'https://spsweb.fltops.jpl.nasa.gov/portaldataops/mpg/MPG_Docs/MPG%20Book/Release/Chapter7-OrbitalMechanics.pdf',
    ].forEach((href, index) => {
      const citation = make('p');
      citation.append(link(lesson.sources[index], href));
      section.append(citation);
    });
  }
  return section;
}
