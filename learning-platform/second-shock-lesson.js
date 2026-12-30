const secondShockLesson = {
  en: {
    overview: [
      'A town’s pump is out for two hours. The tank starts with 55 m³ and falls to 35 m³, still above the 20 m³ line required for adequate pressure. The pump restarts. Water is flowing and the tank is refilling. Could it get through the very same outage again?',
      'If the second outage starts one hour after restart, the tank reaches the required line just as the outage ends. That counts as a service failure. Give the tank two hours to refill instead and it finishes the second outage 5 m³ above the line. Four hours of uninterrupted refill would restore the starting reserve.',
      'The pump restart restores the Capacity to replenish water. Margin rebuilds only as the pump supplies more than the town draws. Adequate pressure today and enough reserve for tomorrow’s outage are different milestones.',
    ],
    application: [
      'Choose how long the pump runs between two identical two-hour outages. The town draws 10 m³ per hour throughout. Pressure is adequate only while the water level stays above 20 m³.',
      'Try one hour of refill, then move the second outage half an hour later. Now set the restored pump to match the draw. How much does waiting help when all the incoming water is already spoken for?',
    ],
    formal: [
      'Let V be the tank volume and let Margin be M = V − 20 m³. Persistence requires M > 0 at every moment, including the last instant of each outage. Each two-hour outage removes 20 m³ at the constant draw of 10 m³ per hour. Immediately after the first outage, V = 35 m³ and M = 15 m³.',
      'Let r be the hours of uninterrupted refill after restart. With the restored pump supplying 15 m³ per hour, the net refill rate is 5 m³ per hour. The Governor stops this refill at 55 m³. The Margin available just before the next outage is M(r) = min(35, 15 + 5r) in cubic meters.',
      'The lowest level during the repeat outage is at its end, so the town needs M(r) > 20. For this pump, that means r > 1. At exactly one hour the tank touches the line. Full reserve returns at r = 4. If the pump supplies only as much as the town draws, Margin stays at 15 m³ and waiting cannot make the repeat outage survivable.',
      'This separates the stock of Margin from the rate at which it can be restored. An outage spends stored water. A working pump rebuilds the reserve only out of its surplus after current demand.',
    ],
    caption: 'The six pillars during refill',
    pillars: [
      'The tank holds water and the restored pump adds up to 15 m³ per hour in this exercise.',
      'The level reading shows how much water remains above the pressure line.',
      'The sensor reports the level and control commands reach the pump.',
      'The refill controller calls for pumping until the tank reaches 55 m³.',
      'Refilling takes electricity and pump time while the town keeps drawing water.',
      'Water above 20 m³ buys time during the next outage.',
    ],
    feedback: 'Pumping raises the water level. The next sensor reading tells the controller whether to keep refilling.',
    wait: 'Refill time before the second outage',
    hoursUnit: 'h',
    rate: 'Delivery after restart',
    rates: ['15 m³/h · surplus refill', '10 m³/h · matches draw'],
    volume: 'Tank volume (m³)',
    time: 'Hours since first outage began',
    pressure: 'Dashed line · required level',
    outages: 'Shaded bands · pump outages',
    metrics: ['Volume when the second outage begins', 'Lowest volume during the second outage'],
    pass: 'Pressure stays adequate.',
    fail: 'Pressure fails.',
  },
  es: {
    overview: [
      'La bomba de una localidad se avería durante dos horas. El depósito pasa de 55 m³ a 35 m³, aún por encima de los 20 m³ necesarios para mantener una presión adecuada. La bomba vuelve a funcionar. Hay agua y el depósito empieza a llenarse. ¿Podría superar otra avería igual?',
      'Si la segunda avería empieza una hora después del reinicio, el depósito toca el nivel requerido justo cuando termina la avería. Eso cuenta como un fallo del servicio. Con dos horas de recarga, el nivel al final de la segunda avería queda 5 m³ por encima de la línea. Tras cuatro horas de recarga ininterrumpida se recuperaría la reserva inicial.',
      'El reinicio de la bomba restablece la Capacidad de reponer agua. El Margen solo se recupera si la bomba aporta más caudal del que consume la localidad. Tener presión suficiente hoy y disponer de reserva para la avería de mañana son dos hitos distintos.',
    ],
    application: [
      'Elige cuánto tiempo funciona la bomba entre dos averías idénticas de dos horas. La localidad consume 10 m³ por hora en todo momento. La presión es suficiente solo mientras el nivel de agua supere los 20 m³.',
      'Prueba con una hora de recarga y luego retrasa media hora la segunda avería. Ahora ajusta la bomba para que iguale el consumo. ¿Cuánto ayuda esperar cuando toda el agua que entra ya se está utilizando?',
    ],
    formal: [
      'Sea V el volumen del depósito y M = V − 20 m³ el Margen. La persistencia exige que M > 0 en todo momento, incluido el último instante de cada avería. Cada avería de dos horas consume 20 m³ con un caudal constante de 10 m³ por hora. Justo después de la primera avería, V = 35 m³ y M = 15 m³.',
      'Sea r el tiempo de recarga ininterrumpida tras el reinicio, en horas. Al aportar la bomba 15 m³ por hora, el caudal neto de recarga es de 5 m³ por hora. El Gobernador detiene la recarga al llegar a 55 m³. El Margen justo antes de la segunda avería es M(r) = min(35, 15 + 5r) en metros cúbicos.',
      'El nivel más bajo durante la segunda avería se alcanza al final, así que se necesita M(r) > 20. Para esta bomba, eso significa r > 1. Con una hora exacta, el nivel toca la línea. La reserva completa vuelve cuando r = 4. Si la bomba aporta solo lo que se consume, el Margen sigue en 15 m³ y esperar no permite superar la segunda avería.',
      'Así se distingue la reserva disponible del ritmo al que puede reponerse. Una avería consume agua almacenada. Una bomba en funcionamiento repone la reserva con el caudal que sobra tras atender la demanda.',
    ],
    caption: 'Los seis pilares durante la recarga',
    pillars: [
      'El depósito almacena agua y la bomba restablecida aporta hasta 15 m³ por hora en este ejercicio.',
      'La lectura del nivel muestra cuánta agua queda por encima de la línea de presión.',
      'El sensor comunica el nivel y las órdenes de control llegan a la bomba.',
      'El controlador mantiene el bombeo hasta que el depósito alcanza 55 m³.',
      'La recarga consume electricidad y tiempo de bombeo mientras la localidad sigue consumiendo agua.',
      'El agua por encima de 20 m³ da tiempo durante la siguiente avería.',
    ],
    feedback: 'El bombeo eleva el nivel. La siguiente lectura indica al controlador si debe mantener la recarga.',
    wait: 'Tiempo de recarga antes de la segunda avería',
    hoursUnit: 'h',
    rate: 'Caudal de la bomba tras el reinicio',
    rates: ['15 m³/h · recarga neta', '10 m³/h · iguala el consumo'],
    volume: 'Volumen del depósito (m³)',
    time: 'Horas desde el comienzo de la primera avería',
    pressure: 'Línea discontinua · nivel requerido',
    outages: 'Franjas sombreadas · averías de la bomba',
    metrics: ['Volumen al comenzar la segunda avería', 'Volumen mínimo durante la segunda avería'],
    pass: 'Se mantiene la presión necesaria.',
    fail: 'Se pierde la presión necesaria.',
  },
  ar: {
    overview: [
      'تتعطّل مضخّة البلدة ساعتين. ينخفض مخزون الخزان من ٥٥ إلى ٣٥ مترًا مكعّبًا، فيبقى فوق مستوى ٢٠ مترًا مكعّبًا اللازم لضغط كافٍ. تعود المضخّة إلى العمل ويبدأ الخزان بالامتلاء. هل يستطيع الخزان تحمّل عطل مماثل؟',
      'إذا بدأ العطل الثاني بعد ساعة من إعادة التشغيل، يبلغ المخزون الحدّ المطلوب في اللحظة التي ينتهي فيها العطل. ويُعدّ بلوغ الحدّ إخفاقًا في الخدمة. أمّا بعد ساعتين من إعادة التعبئة، فينتهي العطل الثاني ويبقى المخزون أعلى من الخطّ بخمسة أمتار مكعّبة. وتستعيد البلدة احتياطيها الأول بعد أربع ساعات متواصلة من التعبئة.',
      'تعيد المضخّة إلى النظام سعة تعويض الماء. ويزداد الهامش عندما يتجاوز ضخّ الماء استهلاك البلدة. توفير ضغط كافٍ الآن وامتلاك احتياطي يكفي للعطل التالي مرحلتان مختلفتان.',
    ],
    application: [
      'اختر مدّة عمل المضخّة بين عطلين متماثلين يدوم كلّ منهما ساعتين. تستهلك البلدة ١٠ أمتار مكعّبة في الساعة طوال الوقت. ويكفي الضغط ما دام المخزون فوق ٢٠ مترًا مكعّبًا.',
      'جرّب ساعة من إعادة التعبئة، ثم أخّر العطل الثاني نصف ساعة. بعد ذلك اجعل ضخّ الماء مساويًا للاستهلاك. ما فائدة الانتظار حين تُستهلك كلّ المياه الواردة؟',
    ],
    formal: [
      'ليكن V حجم الماء في الخزان، وليكن الهامش \u2066M = V − 20 m³\u2069. يتطلّب الاستمرار أن يكون \u2066M > 0\u2069 في كلّ لحظة، بما فيها اللحظة الأخيرة من كلّ عطل. يستهلك كلّ عطل مدّته ساعتان ٢٠ مترًا مكعّبًا عند سحب ثابت يبلغ ١٠ أمتار مكعّبة في الساعة. بعد العطل الأول مباشرةً يكون \u2066V = 35 m³\u2069 و\u2066M = 15 m³\u2069.',
      'ليكن r زمن التعبئة المتواصلة بعد عودة المضخّة، مقيسًا بالساعات. عندما تضخّ المضخّة ١٥ مترًا مكعّبًا في الساعة، يبلغ صافي التعبئة ٥ أمتار مكعّبة في الساعة. يوقف الضابط التعبئة عند ٥٥ مترًا مكعّبًا. والهامش قبيل العطل الثاني بالأمتار المكعّبة هو \u2066M(r) = min(35, 15 + 5r)\u2069.',
      'يبلغ المخزون أدنى مستوى عند نهاية العطل الثاني، لذا يلزم أن يكون \u2066M(r) > 20\u2069. ومع هذه المضخّة يعني ذلك \u2066r > 1\u2069. عند ساعة واحدة بالضبط يلامس الماء الخطّ. ويعود كامل الاحتياطي عندما يكون \u2066r = 4\u2069. وإذا عادل الضخّ الاستهلاك، يبقى الهامش ١٥ مترًا مكعّبًا ولا يتيح الانتظار تحمّل العطل الثاني.',
      'بهذا نميّز حجم الاحتياطي عن معدّل استعادته. يستهلك العطل الماء المخزّن. وتعوّض المضخّة الاحتياطي بما يفيض عن الطلب الجاري.',
    ],
    caption: 'الركائز الستّ أثناء إعادة التعبئة',
    pillars: [
      'يخزّن الخزان الماء، وتضخّ المضخّة بعد عودتها ما يصل إلى ١٥ مترًا مكعّبًا في الساعة في هذا التمرين.',
      'تُبيّن قراءة المستوى كم بقي من الماء فوق خطّ الضغط المطلوب.',
      'يبلّغ المستشعر عن المستوى وتصل أوامر التحكّم إلى المضخّة.',
      'يستمرّ الضابط في طلب الضخّ حتى يبلغ المخزون ٥٥ مترًا مكعّبًا.',
      'تستهلك التعبئة كهرباء ووقت تشغيل فيما تواصل البلدة استهلاك الماء.',
      'يمنح الماء فوق مستوى ٢٠ مترًا مكعّبًا وقتًا خلال العطل التالي.',
    ],
    feedback: 'يرفع الضخّ مستوى الماء. وتُبيّن القراءة التالية للضابط ما إذا كان ينبغي مواصلة التعبئة.',
    wait: 'زمن التعبئة قبل العطل الثاني',
    hoursUnit: 'ساعة',
    rate: 'معدّل الضخّ بعد العودة',
    rates: ['١٥ م³/ساعة · فائض للتعبئة', '١٠ م³/ساعة · يعادل الاستهلاك'],
    volume: 'حجم الماء في الخزان (م³)',
    time: 'الساعات منذ بدء العطل الأول',
    pressure: 'الخطّ المتقطّع · المستوى المطلوب',
    outages: 'المناطق المظلّلة · فترات تعطّل المضخّة',
    metrics: ['حجم الماء عند بدء العطل الثاني', 'أدنى حجم للماء خلال العطل الثاني'],
    pass: 'يبقى الضغط كافيًا.',
    fail: 'يفقد النظام الضغط الكافي.',
  },
};

for (const [language, {overview, application, formal}] of Object.entries(secondShockLesson)) {
  locales[language].content ??= {};
  locales[language].content['second-shock'] = {overview, application, formal};
}

const secondShockStartingVolume = 55;
const secondShockPressureFloor = 20;
const secondShockDraw = 10;
const secondShockOutageHours = 2;

function secondShockTrace(refillHours, pumpRate) {
  const loss = secondShockOutageHours * secondShockDraw;
  const restartVolume = secondShockStartingVolume - loss;
  const secondStart = secondShockOutageHours + refillHours;
  const secondStartVolume = Math.min(
    secondShockStartingVolume,
    restartVolume + refillHours * (pumpRate - secondShockDraw),
  );
  return [
    [0, secondShockStartingVolume],
    [secondShockOutageHours, restartVolume],
    [secondStart, secondStartVolume],
    [secondStart + secondShockOutageHours, secondStartVolume - loss],
  ];
}

function createSecondShockFigure(language, depth) {
  const lesson = secondShockLesson[language];
  const make = (tag, text = '') => Object.assign(document.createElement(tag), {textContent: text});
  if (depth === 'overview') {
    const figure = make('figure');
    figure.className = 'lesson-loop-figure';
    const loop = make('dl');
    loop.className = 'lesson-loop';
    const support = make('dl');
    support.className = 'lesson-loop-support';
    lesson.pillars.forEach((description, index) => {
      const card = make('div');
      card.append(make('dt', pillarGlossary[language][index]), make('dd', description));
      (index < 4 ? loop : support).append(card);
    });
    const feedback = make('p', lesson.feedback);
    feedback.className = 'lesson-loop-feedback';
    figure.append(make('figcaption', lesson.caption), loop, feedback, support);
    return figure;
  }

  const section = make('div');
  section.className = 'lesson-comparison second-shock-comparison';
  const format = new Intl.NumberFormat(language).format;
  const wait = make('select');
  for (let hours = 0; hours <= 4; hours += 0.5) {
    wait.append(new Option(format(hours) + ' ' + lesson.hoursUnit, String(hours)));
  }
  wait.value = '1';
  const rate = make('select');
  [15, 10].forEach((value, index) => rate.append(new Option(lesson.rates[index], String(value))));
  const fields = make('div');
  fields.className = 'second-shock-controls';
  for (const [text, select] of [[lesson.wait, wait], [lesson.rate, rate]]) {
    const label = make('label', text);
    label.append(select);
    fields.append(label);
  }

  const svg = (tag, attributes, text) => {
    const element = document.createElementNS('http://www.w3.org/2000/svg', tag);
    for (const [name, value] of Object.entries(attributes)) element.setAttribute(name, String(value));
    if (text !== undefined) element.textContent = text;
    return element;
  };
  const figure = make('figure');
  const chart = svg('svg', {viewBox: '0 0 400 204', 'aria-hidden': 'true'});
  const x = hour => 32 + hour * 45;
  const y = volume => 181 - (volume - 10) * 3.4;
  const outageBand = hour => svg('rect', {
    x: x(hour), y: y(60), width: x(secondShockOutageHours) - x(0), height: y(10) - y(60),
    class: 'second-shock-outage',
  });
  const secondBand = outageBand(0);
  chart.append(outageBand(0), secondBand);
  for (const level of [10, 20, 30, 40, 50, 60]) {
    chart.append(
      svg('line', {
        x1: x(0), x2: x(8), y1: y(level), y2: y(level),
        class: level === secondShockPressureFloor ? 'second-shock-floor' : 'second-shock-grid',
      }),
      svg('text', {x: 26, y: y(level) + 4, 'text-anchor': 'end'}, format(level)),
    );
  }
  for (let hour = 0; hour <= 8; hour += 2) {
    chart.append(svg('text', {x: x(hour), y: 199, 'text-anchor': 'middle'}, format(hour)));
  }
  const trace = svg('polyline', {class: 'second-shock-trace'});
  const secondStart = svg('circle', {r: 4, class: 'second-shock-start'});
  const end = svg('circle', {r: 5, class: 'second-shock-end'});
  chart.append(trace, secondStart, end);
  const legend = make('p', lesson.pressure + ' ');
  legend.append(make('bdi', '(' + format(secondShockPressureFloor) + ' m³)'), ' · ' + lesson.outages);
  legend.className = 'second-shock-legend';
  figure.append(make('figcaption', lesson.volume), chart, make('p', lesson.time), legend);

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
  const outcome = make('strong');
  summary.append(metrics, outcome);

  function update() {
    const points = secondShockTrace(Number(wait.value), Number(rate.value));
    trace.setAttribute('points', points.map(([hour, level]) => x(hour) + ',' + y(level)).join(' '));
    const [startPoint, endPoint] = points.slice(-2);
    secondBand.setAttribute('x', x(startPoint[0]));
    [[secondStart, startPoint], [end, endPoint]].forEach(([marker, [hour, level]]) => {
      marker.setAttribute('cx', x(hour));
      marker.setAttribute('cy', y(level));
    });
    [startPoint, endPoint].forEach(([, level], index) => {
      values[index].textContent = format(level) + ' m³';
    });
    const passed = endPoint[1] > secondShockPressureFloor;
    section.dataset.result = passed ? 'pass' : 'fail';
    outcome.textContent = passed ? lesson.pass : lesson.fail;
  }
  wait.addEventListener('change', update);
  rate.addEventListener('change', update);
  update();
  section.append(fields, figure, summary);
  return section;
}
