const amtrakCurveLimit = 50;
const amtrakEntrySpeed = 106;

const amtrakLesson = {
  en: {
    overview: [
      'On May 12, 2015, Amtrak Train 188 entered Philadelphia’s Frankford Junction curve at 106 mph. The limit was 50 mph. The engineer applied the emergency brakes as the train entered the curve. It derailed seconds later, killing eight passengers.',
      'The National Transportation Safety Board found that the engineer had lost awareness of where the train was on the route, likely after his attention shifted to an emergency involving another train. Investigators considered that he may have thought the curve was already behind him.',
      'The speed restriction was known. What failed was the link between position, speed, and action. The engineer’s Map of where the train was no longer fit the route. The NTSB identified the lack of positive train control as a contributing factor: at the time, the curve had no automatic system enforcing that limit.',
    ],
    application: [
      'Hold the engineer’s location error fixed. What changes if an independent safeguard uses the train’s actual position and speed to enforce the curve restriction? Compare the accident with the safeguard described by investigators.',
    ],
    formal: [
      'The operating requirement is to enter the curve at or below its speed limit. Map supplies position, speed, and the restriction that applies there. Governor must have the authority to act through the brakes while there is still enough time and distance to meet the limit.',
      'A warning can update the engineer’s Map. Automatic enforcement adds a separate path from sensing a problem to taking action. The NTSB found that positive train control or another system that enforced the curve’s restriction could have prevented this derailment.',
      'The six pillars below describe safe movement through the curve. Separating them shows why better awareness and an independent Governor address different points in the same failure.',
    ],
    caption: 'Speed at entry to the Frankford Junction curve',
    speedLabels: ['Posted limit', 'Train 188 at entry'],
    speedUnit: 'mph',
    choiceLabel: 'How the restriction is enforced',
    choices: ['What happened', 'With automatic enforcement'],
    checkLabels: ['Engineer’s Map', 'Governor at the curve'],
    mapState: 'The engineer loses track of where the train is on the route.',
    governorStates: [
      'The engineer remains responsible for slowing the train. There is no automatic backstop enforcing this curve’s limit.',
      'An independent system checks position and speed against the restriction and can apply the brakes in time.',
    ],
    outcomes: [
      'The train enters above the speed limit. The emergency braking comes too late to prevent the derailment.',
      'The same location error can occur, while enforcement prevents entry at excessive speed. This is the safeguard the NTSB found could have prevented the accident.',
    ],
    pillars: [
      'Track, locomotive, and brakes provide the means to move and slow the train.',
      'The route, speed limits, and estimated position describe which restriction applies.',
      'Operating rules, cab indications, and control commands connect speed decisions to the train.',
      'The engineer controls speed. An automatic backstop can enforce the restriction independently.',
      'Slowing dissipates kinetic energy and takes time and distance.',
      'Time and distance before the curve give the system room to detect the problem and slow the train.',
    ],
    source: 'NTSB investigation · Amtrak Train 188',
  },
  es: {
    overview: [
      'El 12 de mayo de 2015, el tren 188 de Amtrak entró en la curva de Frankford Junction, en Filadelfia, a 106 millas por hora. El límite era de 50. El maquinista accionó el freno de emergencia al entrar en la curva. El tren descarriló segundos después y murieron ocho pasajeros.',
      'La Junta Nacional de Seguridad en el Transporte de Estados Unidos determinó que el maquinista perdió la noción de dónde estaba el tren, probablemente al prestar atención a una emergencia de otro tren. Los investigadores consideraron que pudo creer que ya había pasado la curva.',
      'La restricción de velocidad era conocida. Falló el vínculo entre posición, velocidad y acción. El Mapa mental del maquinista dejó de corresponder al recorrido. La Junta señaló como factor contribuyente la falta de control positivo del tren: en ese momento, ningún sistema automático hacía cumplir el límite de esa curva.',
    ],
    application: [
      'Mantén el mismo error de ubicación del maquinista. ¿Qué cambia si una protección independiente usa la posición y velocidad reales del tren para hacer cumplir el límite? Compara el accidente con la protección descrita por los investigadores.',
    ],
    formal: [
      'El tren debe entrar en la curva a una velocidad igual o inferior al límite. El Mapa aporta la posición, la velocidad y la restricción aplicable. El Gobernador debe poder accionar los frenos mientras aún queden tiempo y distancia para cumplirla.',
      'Un aviso puede actualizar el Mapa del maquinista. La intervención automática añade una vía independiente entre detectar el problema y actuar. La Junta concluyó que el control positivo del tren u otro sistema que hiciera cumplir el límite de la curva podría haber evitado el descarrilamiento.',
      'Los seis pilares describen el paso seguro por la curva. Separarlos explica por qué mejorar la percepción del maquinista y añadir un Gobernador independiente actúan en puntos distintos del mismo fallo.',
    ],
    caption: 'Velocidad al entrar en la curva de Frankford Junction',
    speedLabels: ['Límite señalado', 'Tren 188 al entrar'],
    speedUnit: 'mi/h',
    choiceLabel: 'Cómo se hace cumplir el límite',
    choices: ['Lo que ocurrió', 'Con intervención automática'],
    checkLabels: ['Mapa del maquinista', 'Gobernador en la curva'],
    mapState: 'El maquinista pierde la noción de dónde está el tren en el recorrido.',
    governorStates: [
      'El maquinista sigue a cargo de reducir la velocidad. Ninguna protección automática hace cumplir el límite de esa curva.',
      'Un sistema independiente compara la posición y la velocidad con la restricción y puede accionar los frenos a tiempo.',
    ],
    outcomes: [
      'El tren entra por encima del límite. El frenado de emergencia llega demasiado tarde para evitar el descarrilamiento.',
      'Puede ocurrir el mismo error de ubicación, y la intervención evita entrar a velocidad excesiva. Es la protección que, según la Junta, podría haber evitado el accidente.',
    ],
    pillars: [
      'Las vías, la locomotora y los frenos permiten mover y ralentizar el tren.',
      'El recorrido, los límites y la posición estimada indican qué restricción se aplica.',
      'Las reglas de operación, las indicaciones de cabina y los mandos conectan las decisiones de velocidad con el tren.',
      'El maquinista regula la velocidad. Una protección automática puede imponer el límite de forma independiente.',
      'Reducir la velocidad disipa energía cinética y requiere tiempo y distancia.',
      'El tiempo y la distancia antes de la curva dejan margen para detectar el problema y ralentizar el tren.',
    ],
    source: 'Investigación de la NTSB · Tren 188 de Amtrak',
  },
  ar: {
    overview: [
      'في ١٢ مايو ٢٠١٥، دخل قطار أمتراك ١٨٨ منحنى تقاطع فرانكفورد في فيلادلفيا بسرعة ١٠٦ أميال في الساعة. كان الحدّ ٥٠ ميلًا في الساعة. استخدم السائق مكابح الطوارئ عند دخول المنحنى. وخرج القطار عن السكة بعد ثوانٍ، مما أسفر عن مقتل ثمانية ركّاب.',
      'خلص المجلس الوطني الأمريكي لسلامة النقل إلى أن السائق فقد إدراكه لموقع القطار على المسار، على الأرجح بعدما تحوّل انتباهه إلى حالة طارئة تخصّ قطارًا آخر. ورجّح المحقّقون أنه ربما ظنّ أن المنحنى أصبح خلفه.',
      'كان حدّ السرعة معروفًا. وتعطّلت الصلة بين الموقع والسرعة والفعل. لم تعد خريطة السائق لموقعه تطابق المسار. وعدّ المجلس غياب نظام التحكّم الإيجابي بالقطار عاملًا مساهمًا، إذ لم يكن هناك وقتها نظام آلي يفرض حدّ السرعة في هذا المنحنى.',
    ],
    application: [
      'افترض أن السائق يقع في خطأ الموقع نفسه. ما الذي يتغيّر إذا استخدمت وسيلة حماية مستقلّة موقع القطار وسرعته الفعليين لفرض الحدّ عند المنحنى؟ قارن الحادث بوسيلة الحماية التي وصفها المحقّقون.',
    ],
    formal: [
      'المطلوب أن يدخل القطار المنحنى بسرعة لا تتجاوز الحدّ. وتوفّر الخريطة الموقع والسرعة والقيد المطبّق فيه. ويجب أن يستطيع الضابط تشغيل المكابح بينما يكفي الوقت وتكفي المسافة للالتزام بالحدّ.',
      'قد يحدّث التنبيه خريطة السائق. ويضيف التدخّل الآلي مسارًا مستقلًا يصل اكتشاف المشكلة بالفعل. وخلص المجلس إلى أن التحكّم الإيجابي بالقطار أو نظامًا آخر يفرض حدّ المنحنى كان يمكن أن يمنع الخروج عن السكة.',
      'تصف الركائز الست أدناه المرور الآمن عبر المنحنى. ويساعد فصلها على فهم كيف يعالج تحسين إدراك الموقع وإضافة ضابط مستقل نقطتين مختلفتين في الإخفاق نفسه.',
    ],
    caption: 'السرعة عند دخول منحنى تقاطع فرانكفورد',
    speedLabels: ['الحدّ المعلن', 'القطار ١٨٨ عند الدخول'],
    speedUnit: 'ميل/ساعة',
    choiceLabel: 'طريقة فرض حدّ السرعة',
    choices: ['ما حدث', 'مع فرض الحدّ آليًا'],
    checkLabels: ['خريطة السائق', 'الضابط عند المنحنى'],
    mapState: 'يفقد السائق إدراكه لموقع القطار على المسار.',
    governorStates: [
      'يظلّ خفض السرعة مسؤولية السائق. ولا توجد وسيلة آلية تفرض حدّ هذا المنحنى.',
      'يقارن نظام مستقل الموقع والسرعة بالقيد، ويمكنه تشغيل المكابح في الوقت المناسب.',
    ],
    outcomes: [
      'يدخل القطار بسرعة تتجاوز الحدّ، ولا يأتي الكبح الطارئ في الوقت الكافي لمنع خروجه عن السكة.',
      'قد يقع خطأ الموقع نفسه، لكنّ فرض الحدّ يمنع دخول المنحنى بسرعة مفرطة. وهذه هي وسيلة الحماية التي رأى المجلس أنها كانت قادرة على منع الحادث.',
    ],
    pillars: [
      'توفّر السكة والقاطرة والمكابح وسائل تحريك القطار وإبطائه.',
      'يحدّد المسار وحدود السرعة والموقع المقدّر القيد الواجب تطبيقه.',
      'تربط قواعد التشغيل وإشارات المقصورة وأوامر التحكّم قرارات السرعة بحركة القطار.',
      'يتحكّم السائق في السرعة، ويمكن لوسيلة آلية فرض الحدّ بشكل مستقل.',
      'يبدّد الإبطاء طاقة الحركة ويتطلّب وقتًا ومسافة.',
      'يتيح الوقت والمسافة قبل المنحنى مجالًا لاكتشاف المشكلة وإبطاء القطار.',
    ],
    source: 'تحقيق المجلس الوطني لسلامة النقل · قطار أمتراك ١٨٨',
  },
};

for (const [language, {overview, application, formal}] of Object.entries(amtrakLesson)) {
  locales[language].content ??= {};
  locales[language].content.amtrak = {overview, application, formal};
}

function createAmtrakFigure(language, depth) {
  const lesson = amtrakLesson[language];
  const make = (tag, text = '') => Object.assign(document.createElement(tag), {textContent: text});
  const section = make('div');
  section.className = 'amtrak-figure';
  if (depth === 'overview') {
    const figure = make('figure');
    const format = new Intl.NumberFormat(language).format;
    figure.append(make('figcaption', lesson.caption));
    [amtrakCurveLimit, amtrakEntrySpeed].forEach((speed, index) => {
      const row = make('div');
      row.className = 'amtrak-speed-row';
      const value = make('bdi', format(speed) + ' ' + lesson.speedUnit);
      const bar = make('div');
      bar.className = 'amtrak-speed-bar';
      bar.style.width = (speed / amtrakEntrySpeed * 100) + '%';
      if (speed > amtrakCurveLimit) bar.dataset.exceeded = '';
      bar.setAttribute('aria-hidden', 'true');
      row.append(make('strong', lesson.speedLabels[index]), ' · ', value, bar);
      figure.append(row);
    });
    section.append(figure);
  } else if (depth === 'application') {
    section.classList.add('lesson-comparison');
    const label = make('label', lesson.choiceLabel);
    const select = make('select');
    lesson.choices.forEach((name, index) => select.append(new Option(name, String(index))));
    label.append(select);
    const view = make('div');
    view.setAttribute('aria-live', 'polite');
    view.setAttribute('aria-atomic', 'true');
    const checks = make('dl');
    checks.className = 'amtrak-checks';
    const values = lesson.checkLabels.map(text => {
      const check = make('div');
      const value = make('dd');
      check.append(make('dt', text), value);
      checks.append(check);
      return value;
    });
    values[0].textContent = lesson.mapState;
    const outcome = make('div');
    function showEnforcement() {
      const index = select.selectedIndex;
      values[1].textContent = lesson.governorStates[index];
      outcome.textContent = lesson.outcomes[index];
    }
    select.addEventListener('change', showEnforcement);
    showEnforcement();
    view.append(checks, outcome);
    section.append(label, view);
  } else {
    const pillars = make('dl');
    pillarGlossary[language].forEach((pillar, index) =>
      pillars.append(make('dt', pillar), make('dd', lesson.pillars[index])));
    section.append(pillars);
  }
  if (depth !== 'application') {
    const citation = make('p');
    citation.append(link(lesson.source, 'https://www.ntsb.gov/investigations/AccidentReports/Reports/RAR1602.pdf'));
    section.append(citation);
  }
  return section;
}
