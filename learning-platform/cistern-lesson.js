const cisternLesson = {
  en: {
    overview: [
      'Kate Meyer defines the Governor as “the physical architecture of negative feedback,” which enforces the system’s operational boundaries.',
      'Flush a toilet and the cistern refills. As the water rises, it lifts a float. At the fill line, the float’s linkage closes the inlet valve. The rise in water triggers the action that stops it.',
      'Now let the inlet valve stick open. The float still rises and the linkage still calls for shutoff. Water keeps entering, uses up the space above the normal fill line, and drains into the bowl once it reaches the overflow tube.',
    ],
    application: [
      'At Three Mile Island Unit 2 in 1979, a rise in pressure opened a relief valve. The valve was supposed to close when pressure fell, but it stuck open and coolant continued to escape.',
      'The control room indication led operators to believe the valve had closed. Two parts of the feedback loop failed in different ways. The Governor failed to close the valve, and the Map failed to show that coolant was still escaping.',
      'An accurate indication could have helped operators recognize the problem sooner. The mechanical failure would still have required an intervention to stop the loss.',
    ],
    formal: [
      'In a simplified model, let h be water level and hₛ the normal fill level. The float represents h (Map), and the linkage transmits its motion (Protocol). The inlet valve implements the Governor. As h approaches hₛ, the mechanism reduces inflow. At hₛ, it shuts the inlet.',
      'The cistern and inlet provide Capacity to store and replenish water. The inflow spends water from the supply (Toll). The volume between the normal fill line and the overflow opening is Margin against overshoot. A larger gap delays the overflow if the inlet sticks open.',
      'The water balance is dV/dt = inflow − outflow. At the overflow level, outflow can balance inflow and hold the level nearly steady even while water consumption continues. To test this Governor, check both the level and whether the inlet actually shuts.',
    ],
    label: 'Inlet valve',
    states: ['Working normally', 'Stuck open'],
    fillLine: 'Normal fill line',
    overflowLine: 'Overflow opening',
    outcomes: [
      'The valve closes at the fill line. The water level holds and the cistern stops drawing water.',
      'The valve stays open. The level reaches the overflow opening, and water keeps flowing into the bowl.',
    ],
    source: 'NRC backgrounder on the Three Mile Island accident',
  },
  es: {
    overview: [
      'Kate Meyer define el Gobernador como la arquitectura física de la retroalimentación negativa que hace respetar los límites operativos del sistema.',
      'Tiras de la cadena y la cisterna vuelve a llenarse. Al subir, el agua levanta un flotador. Al llegar al nivel de llenado, el mecanismo del flotador cierra la válvula de entrada. La subida del agua provoca la acción que la detiene.',
      'Imagina que la válvula se atasca abierta. El flotador sigue subiendo y el mecanismo sigue pidiendo el cierre. El agua sigue entrando, ocupa el espacio por encima del nivel normal y, al alcanzar el rebosadero, pasa a la taza.',
    ],
    application: [
      'En 1979, en la unidad 2 de Three Mile Island, un aumento de presión abrió una válvula de alivio. Debía cerrarse cuando bajara la presión, pero se atascó abierta y el refrigerante siguió escapando.',
      'La indicación de la sala de control hizo creer a los operadores que la válvula se había cerrado. Dos partes del circuito fallaron de formas distintas. El Gobernador no cerró la válvula, y el Mapa no mostró que seguía escapando refrigerante.',
      'Una indicación correcta habría podido ayudar a detectar el problema antes. El fallo mecánico habría seguido requiriendo una intervención para detener la pérdida.',
    ],
    formal: [
      'En un modelo simplificado, sea h el nivel del agua y hₛ el nivel normal de llenado. El flotador representa h (Mapa), y el mecanismo transmite su movimiento (Protocolo). La válvula de entrada ejerce de Gobernador. Al acercarse h a hₛ, el mecanismo reduce la entrada de agua. Al llegar a hₛ, la cierra.',
      'La cisterna y la entrada aportan Capacidad para almacenar y reponer agua. Cada llenado consume agua del suministro (Coste). El volumen entre el nivel normal y el rebosadero es el Margen para absorber un exceso de llenado. Si la válvula queda abierta, un margen mayor retrasa el desbordamiento.',
      'El balance del agua es dV/dt = entrada − salida. Al alcanzar el rebosadero, la salida puede compensar la entrada y mantener el nivel casi constante mientras sigue el consumo. Para comprobar este Gobernador, observa el nivel y verifica que la entrada se cierre realmente.',
    ],
    label: 'Válvula de entrada',
    states: ['Funciona normalmente', 'Atascada abierta'],
    fillLine: 'Nivel normal de llenado',
    overflowLine: 'Abertura del rebosadero',
    outcomes: [
      'La válvula cierra al llegar al nivel normal. El nivel se mantiene y la cisterna deja de consumir agua.',
      'La válvula sigue abierta. El agua llega al rebosadero y sigue pasando a la taza.',
    ],
    source: 'Resumen del accidente de Three Mile Island de la NRC',
  },
  ar: {
    overview: [
      'تعرّف كيت ماير الضابط بأنه البنية المادية للتغذية الراجعة السلبية التي تفرض حدود تشغيل النظام.',
      'بعد تشغيل دفق المرحاض، يمتلئ الخزان من جديد. ومع ارتفاع الماء ترتفع العوّامة. وعند بلوغ مستوى الملء، تغلق وصلة العوّامة صمام الدخول. هكذا يؤدّي ارتفاع الماء إلى الفعل الذي يوقف ارتفاعه.',
      'تخيّل الآن أن صمام الدخول علق مفتوحًا. لا تزال العوّامة ترتفع والوصلة تحاول إغلاق الصمام. يستمر دخول الماء ويملأ الحيّز فوق مستوى الملء المعتاد، ثم ينساب إلى حوض المرحاض حين يصل إلى أنبوب الفائض.',
    ],
    application: [
      'في الوحدة الثانية من محطة ثري مايل آيلاند عام ١٩٧٩، أدّى ارتفاع الضغط إلى فتح صمام تنفيس. كان من المفترض أن يُغلق حين ينخفض الضغط، لكنه علق مفتوحًا واستمر تسرّب سائل التبريد.',
      'أوحت إشارة غرفة التحكم للمشغّلين بأن الصمام قد أُغلق. تعطل جزءان من حلقة التغذية الراجعة بطريقتين مختلفتين. أخفق الضابط في إغلاق الصمام، ولم تُظهر الخريطة استمرار تسرّب سائل التبريد.',
      'كان من الممكن أن تساعد إشارة دقيقة في كشف المشكلة مبكرًا. وكان العطل الميكانيكي سيظل يتطلب تدخّلًا لوقف التسرّب.',
    ],
    formal: [
      'في نموذج مبسّط، تمثّل العوّامة مستوى الماء (الخريطة)، وتنقل الوصلة حركتها (البروتوكول). ويؤدي صمام الدخول دور الضابط. ومع اقتراب الماء من مستوى الملء المعتاد، تقلّل الآلية التدفق الداخل. وعند بلوغ ذلك المستوى تغلق الصمام.',
      'يوفّر الخزان والمدخل السعة لتخزين الماء وتعويضه. واستهلاك ماء الإمداد جزء من الكلفة. والحيّز بين مستوى الملء وفتحة الفائض هو الهامش الذي يستوعب الزيادة. وإذا علِق الصمام مفتوحًا، فإن زيادة الهامش تؤخّر بلوغ فتحة الفائض.',
      'يتغيّر حجم الماء بمقدار التدفق الداخل مطروحًا منه التدفق الخارج. وعند فتحة الفائض قد يساوي التدفق الخارج التدفق الداخل، فيستقر مستوى الماء تقريبًا رغم استمرار استهلاكه. لاختبار الضابط، تحقّق من مستوى الماء ومن أن المدخل قد أُغلق فعلًا.',
    ],
    label: 'صمام الدخول',
    states: ['يعمل بصورة طبيعية', 'عالق في وضع الفتح'],
    fillLine: 'مستوى الملء المعتاد',
    overflowLine: 'فتحة الفائض',
    outcomes: [
      'يغلق الصمام عند مستوى الملء. يثبت مستوى الماء ويتوقف الخزان عن سحب الماء.',
      'يبقى الصمام مفتوحًا. يصل الماء إلى فتحة الفائض ويستمر تدفّقه إلى حوض المرحاض.',
    ],
    source: 'ملخّص هيئة الرقابة النووية لحادث ثري مايل آيلاند',
  },
};

for (const [language, {overview, application, formal}] of Object.entries(cisternLesson)) {
  locales[language].content ??= {};
  locales[language].content.cistern = {overview, application, formal};
}

function createCisternComparison(language) {
  const lesson = cisternLesson[language];
  const panel = document.createElement('div');
  panel.className = 'lesson-comparison';
  const label = document.createElement('label');
  const select = document.createElement('select');
  lesson.states.forEach((name, index) => select.append(new Option(name, String(index))));
  label.append(lesson.label, select);

  const diagram = document.createElement('div');
  diagram.className = 'cistern-diagram';
  diagram.setAttribute('aria-hidden', 'true');
  const water = document.createElement('div');
  water.className = 'cistern-water';
  const fillLine = document.createElement('div');
  fillLine.className = 'cistern-mark cistern-fill-line';
  fillLine.textContent = lesson.fillLine;
  const overflowLine = document.createElement('div');
  overflowLine.className = 'cistern-mark cistern-overflow-line';
  overflowLine.textContent = lesson.overflowLine;
  diagram.append(water, fillLine, overflowLine);

  const outcome = document.createElement('p');
  outcome.className = 'cistern-outcome';
  outcome.setAttribute('aria-live', 'polite');
  function showState() {
    diagram.dataset.stuck = String(select.selectedIndex === 1);
    outcome.textContent = lesson.outcomes[select.selectedIndex];
  }
  select.addEventListener('change', showState);
  showState();
  panel.append(label, diagram, outcome);
  return panel;
}
