const tickerCapacity = 10;
const tickerArrivals = [[6, 6], [14, 14], [14, 14, 6, 6]];

const blackMondayLesson = {
  en: {
    overview: [
      'On Black Monday, October 19, 1987, the stock market was moving faster than the ticker could report it. A price on the tape could accurately describe a sale and still tell traders very little about the market they were facing. The U.S. General Accounting Office found that last-sale ticker reports lagged by as much as two hours on October 19 and 20.',
      'The service that had to persist was timely reporting of completed trades. The surge used up spare reporting Capacity. Reports backed up and the Protocol delivered them late, so the Map traders saw described earlier conditions. Reporting delays were one of several strains during the crash.',
    ],
    application: [
      'Try a simplified ticker that starts with an empty queue and can publish ten reports per minute. Choose a pattern of incoming reports. The numbers illustrate how a backlog forms and clears.',
    ],
    formal: [
      'Let Q be the number of reports waiting at the start of a minute, A the new arrivals, and C the publishing capacity for that minute. In the simplified queue, the next backlog is max(0, Q + A − C). Arrivals above capacity build a queue. Once arrivals fall below capacity, the spare throughput can clear it over successive minutes.',
      'Timeliness is a separate service requirement. The age of a displayed report is its publication time minus its execution time. A report can pass an accuracy check and fail a maximum-age check. Backlog counts alone do not establish the age of a particular report.',
      'The six pillars below describe the reporting service and its connections to trading. The queue illustrates one mechanism documented during Black Monday. It does not reconstruct historical volumes or explain the crash as a whole.',
    ],
    caption: 'How a completed trade reaches the ticker',
    steps: [
      ['Trade completes', 'A price and execution time describe the sale.'],
      ['Report waits', 'New reports arrive faster than the service can publish them.'],
      ['Ticker displays the sale', 'The price can be correct for the time of the trade and stale for a decision now.'],
    ],
    choiceLabel: 'Incoming trade reports',
    choices: ['Steady flow', 'Two-minute surge', 'Surge followed by lighter traffic'],
    labels: ['Minute', 'New reports', 'Published', 'Still waiting'],
    timestampPrompt: 'Would adding a timestamp solve the delay?',
    timestampAnswer: 'A timestamp helps readers recognize a stale report. Recent trades may still be waiting for publication. Fixing delivery requires bringing report age back within the time people have to act.',
    pillars: [
      'Reporting infrastructure and the people and equipment that process and display trade records.',
      'The prices and execution times that describe completed trades.',
      'The reporting path from completed trade to ticker. A backlog delays the handoff.',
      'Exchange operating controls and the rules that govern the flow of messages and orders.',
      'Matching, recording, checking, and publishing each trade takes resources and time.',
      'Spare reporting throughput above ordinary demand absorbs a temporary surge.',
    ],
    sources: ['GAO investigation · Recent sales and ticker delays', 'Federal Reserve staff analysis · The 1987 crash'],
  },
  es: {
    overview: [
      'El Lunes Negro, 19 de octubre de 1987, la bolsa cambiaba más deprisa de lo que podía informar la cinta de cotizaciones. Un precio podía describir con exactitud una venta y decir muy poco sobre el mercado del momento. La oficina de fiscalización de Estados Unidos constató que los informes de las últimas ventas se retrasaron hasta dos horas los días 19 y 20 de octubre.',
      'Lo que debía persistir era la publicación oportuna de las operaciones realizadas. El aumento de actividad agotó la Capacidad sobrante. Los informes se acumularon y el Protocolo los entregó tarde, así que el Mapa mostraba condiciones anteriores. Los retrasos fueron una de varias presiones durante la caída.',
    ],
    application: [
      'Prueba un sistema simplificado que empieza con la cola vacía y puede publicar diez informes por minuto. Elige un patrón de llegadas. Los números ilustran cómo se forma y se vacía una cola.',
    ],
    formal: [
      'Sea Q el número de informes en espera al inicio del minuto, A las nuevas llegadas y C la capacidad de publicación. En esta cola simplificada quedan max(0, Q + A − C) informes. Si las llegadas exceden la capacidad, la cola crece. Cuando vuelven a bajar, el ritmo sobrante puede vaciarla en minutos sucesivos.',
      'La puntualidad es otro requisito del servicio. La antigüedad de un informe es la hora de publicación menos la hora de ejecución. Puede superar la comprobación de exactitud y fallar el límite de antigüedad. El tamaño de la cola por sí solo no indica cuánto lleva esperando un informe concreto.',
      'Los seis pilares describen el servicio de información y su conexión con las operaciones bursátiles. La cola ilustra un mecanismo documentado durante el Lunes Negro. No reconstruye los volúmenes históricos ni explica toda la caída.',
    ],
    caption: 'Cómo llega una operación realizada a la cinta',
    steps: [
      ['Se realiza la operación', 'El precio y la hora de ejecución describen la venta.'],
      ['El informe espera', 'Llegan informes más rápido de lo que pueden publicarse.'],
      ['La cinta muestra la venta', 'El precio puede ser correcto para la hora de la operación y estar desactualizado para una decisión actual.'],
    ],
    choiceLabel: 'Llegada de informes de operaciones',
    choices: ['Flujo constante', 'Aumento durante dos minutos', 'Aumento seguido de menos tráfico'],
    labels: ['Minuto', 'Informes nuevos', 'Publicados', 'En espera'],
    timestampPrompt: '¿Indicar la hora resolvería el retraso?',
    timestampAnswer: 'Indicar la hora ayuda a reconocer un informe antiguo. Las operaciones recientes pueden seguir pendientes de publicación. Para corregir la entrega, su antigüedad debe volver a quedar dentro del tiempo disponible para actuar.',
    pillars: [
      'Infraestructura, personal y equipos que procesan y muestran los informes de operaciones.',
      'Precios y horas de ejecución que describen las operaciones realizadas.',
      'El camino del informe desde la operación hasta la cinta. La cola retrasa la entrega.',
      'Controles de la bolsa y reglas que regulan el flujo de mensajes y órdenes.',
      'Casar, registrar, comprobar y publicar cada operación requiere recursos y tiempo.',
      'La capacidad adicional de publicación sobre la demanda habitual absorbe un aumento temporal.',
    ],
    sources: ['Investigación de la GAO · Ventas recientes y retrasos', 'Análisis de personal de la Reserva Federal · La caída de 1987'],
  },
  ar: {
    overview: [
      'في الاثنين الأسود، ١٩ أكتوبر ١٩٨٧، تغيّرت سوق الأسهم أسرع مما استطاع شريط الأسعار الإبلاغ عنه. قد يصف السعر المعروض صفقةً بدقّة ولا يخبر المتداولين إلا بالقليل عن السوق التي يواجهونها حينئذ. ووجد مكتب المحاسبة العام الأمريكي أن تقارير أحدث الصفقات تأخّرت حتى ساعتين يومي ١٩ و٢٠ أكتوبر.',
      'كان المطلوب استمرار الإبلاغ عن الصفقات المكتملة في الوقت المناسب. واستنفد اندفاع النشاط السعة الاحتياطية للإبلاغ. تراكمت التقارير وأوصلها البروتوكول متأخّرة، فأصبحت الخريطة المعروضة تصف ظروفًا سابقة. وكان التأخير أحد ضغوط عديدة خلال الانهيار.',
    ],
    application: [
      'جرّب نظام عرض مبسّطًا يبدأ بطابور فارغ وينشر عشرة تقارير في الدقيقة. اختر نمط وصول التقارير. توضّح الأرقام كيف يتكوّن التراكم وكيف يزول.',
    ],
    formal: [
      'احسب التقارير المنتظرة في بداية الدقيقة، وأضف التقارير الجديدة واطرح سعة النشر في تلك الدقيقة. ويكون المتبقّي صفرًا إذا كانت السعة تكفي لنشر الجميع. وتكبر قائمة الانتظار حين تتجاوز التقارير الجديدة السعة، ويمكن للسعة الفائضة تفريغها تدريجيًا حين ينخفض التدفق.',
      'التوقيت شرط منفصل للخدمة. عمر التقرير المعروض هو وقت نشره مطروحًا منه وقت تنفيذ الصفقة. قد يجتاز التقرير فحص الدقّة ويتجاوز الحدّ المسموح لعمره. ولا يكفي عدد التقارير المنتظرة لمعرفة عمر تقرير بعينه.',
      'تصف الركائز الست خدمة الإبلاغ وصلتها بالتداول. ويوضّح الطابور إحدى الآليات الموثّقة خلال الاثنين الأسود. ولا يعيد بناء حجم التداول التاريخي أو يفسّر الانهيار كله.',
    ],
    caption: 'كيف تصل الصفقة المكتملة إلى شريط الأسعار',
    steps: [
      ['تُنفّذ الصفقة', 'يصف السعر ووقت التنفيذ عملية البيع.'],
      ['ينتظر التقرير', 'تصل التقارير الجديدة أسرع مما يمكن نشرها.'],
      ['يُعرض سعر الصفقة', 'قد يكون السعر دقيقًا لوقت الصفقة وقديمًا لاتخاذ قرار الآن.'],
    ],
    choiceLabel: 'التقارير الواردة عن الصفقات',
    choices: ['تدفّق مستقر', 'ارتفاع لدقيقتين', 'ارتفاع يتبعه انخفاض في التدفق'],
    labels: ['الدقيقة', 'التقارير الجديدة', 'المنشورة', 'قيد الانتظار'],
    timestampPrompt: 'هل تحلّ إضافة وقت الصفقة مشكلة التأخير؟',
    timestampAnswer: 'يساعد وقت الصفقة القارئ على معرفة أن التقرير قديم. وقد تظلّ تقارير الصفقات الأحدث قيد الانتظار. ويتطلّب إصلاح التسليم أن يعود عمر التقرير إلى الحدّ الذي يسمح بالتصرف في الوقت المناسب.',
    pillars: [
      'البنية التحتية للإبلاغ والأشخاص والمعدّات التي تعالج سجلات الصفقات وتعرضها.',
      'الأسعار وأوقات التنفيذ التي تصف الصفقات المكتملة.',
      'مسار الإبلاغ من تنفيذ الصفقة إلى الشريط. ويؤخّر التراكم التسليم.',
      'ضوابط تشغيل البورصة والقواعد التي تنظّم تدفّق الرسائل والأوامر.',
      'تتطلّب مطابقة الأوامر وتسجيل الصفقة وفحصها ونشرها موارد ووقتًا.',
      'تستوعب سعة الإبلاغ الاحتياطية فوق الطلب المعتاد الزيادة المؤقّتة.',
    ],
    sources: ['تحقيق مكتب المحاسبة العام · الصفقات الأخيرة وتأخير عرضها', 'تحليل باحثي الاحتياطي الفدرالي · انهيار ١٩٨٧'],
  },
};

for (const [language, {overview, application, formal}] of Object.entries(blackMondayLesson)) {
  locales[language].content ??= {};
  locales[language].content['black-monday'] = {overview, application, formal};
}

function createBlackMondayFigure(language, depth) {
  const lesson = blackMondayLesson[language];
  const make = (tag, text = '') => Object.assign(document.createElement(tag), {textContent: text});
  const section = make('div');
  section.className = 'black-monday-figure';
  if (depth === 'overview') {
    const figure = make('figure');
    const steps = make('ol');
    steps.className = 'ticker-steps';
    for (const [name, description] of lesson.steps) {
      const item = make('li');
      item.append(make('strong', name), make('span', description));
      steps.append(item);
    }
    figure.append(make('figcaption', lesson.caption), steps);
    section.append(figure);
  } else if (depth === 'application') {
    section.classList.add('lesson-comparison');
    const label = make('label', lesson.choiceLabel);
    const select = make('select');
    lesson.choices.forEach((name, index) => select.append(new Option(name, String(index))));
    label.append(select);
    const result = make('ol');
    result.className = 'ticker-steps';
    result.setAttribute('aria-live', 'polite');
    const format = new Intl.NumberFormat(language).format;
    function showQueue() {
      let backlog = 0;
      const periods = tickerArrivals[select.selectedIndex].map((arrivals, index) => {
        const published = Math.min(tickerCapacity, backlog + arrivals);
        backlog += arrivals - published;
        const row = make('li');
        const waiting = make('span', lesson.labels[3] + ' · ' + format(backlog));
        waiting.className = 'ticker-waiting';
        row.append(make('strong', lesson.labels[0] + ' ' + format(index + 1)),
          make('span', lesson.labels[1] + ' · ' + format(arrivals)),
          make('span', lesson.labels[2] + ' · ' + format(published)), waiting);
        return row;
      });
      result.replaceChildren(...periods);
    }
    select.addEventListener('change', showQueue);
    showQueue();
    const reflection = make('details');
    reflection.append(make('summary', lesson.timestampPrompt), make('p', lesson.timestampAnswer));
    section.append(label, result, reflection);
  } else {
    const pillars = make('dl');
    pillarGlossary[language].forEach((pillar, index) =>
      pillars.append(make('dt', pillar), make('dd', lesson.pillars[index])));
    section.append(pillars);
    [
      'https://www.gao.gov/assets/ggd-88-38.pdf#page=77',
      'https://www.federalreserve.gov/pubs/feds/2007/200713/200713pap.pdf#page=10',
    ].forEach((href, index) => {
      const citation = make('p');
      citation.append(link(lesson.sources[index], href));
      section.append(citation);
    });
  }
  return section;
}
