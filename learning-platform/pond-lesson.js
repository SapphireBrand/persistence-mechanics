const pondSeason = {startingStock: 100, replenishment: 20, catches: [30, 30, 20]};

const pondLesson = {
  en: {
    overview: [
      'Kate Meyer defines Toll as “the irreducible metabolic energy required to transition the system from State A to State B.”',
      'You catch one more fish in the village pond. You get the fish and pay the time and effort of catching it. The breeding stock is now one fish smaller, and everyone who depends on the pond shares that loss.',
      'The village council can add a fee per fish, placing another cost on the decision to catch one more. Compare three versions of the same season. Each starts with 100 fish and adds 20 through reproduction.',
    ],
    application: [
      'The U.S. Acid Rain Program required covered power plants to hold an allowance for each ton of sulfur dioxide emitted. Using an allowance had a cost even if the plant received it for free. The plant gave up the chance to sell it or save it for later.',
      'A plant could use an allowance or pay to avoid the emission and keep the allowance. The allowance adds a Toll to the individual decision. The cap on allowances issued is a separate constraint set by the Governor.',
      'If one plant buys an allowance and keeps emitting, the trade shifts who can emit within the shared budget. When judging emissions over a period, account for allowances saved from earlier years.',
    ],
    formal: [
      'For one season, let S₀ be the starting stock, R the fish added through reproduction, and H the total catch. The ending stock is S₁ = S₀ + R − H. The stock holds steady when H = R and declines when H > R. Reproduction is held fixed for this comparison.',
      'On the fisher’s side of the boundary, catching one more fish is worthwhile when its value exceeds the extra time and effort plus any fee. On the pond’s side, that catch removes one fish in every case. The fee adds a decision cost for the fisher. The physical draw on the stock changes when the catch changes.',
      'The council acts as Governor by setting the fee. Fish stock and habitat support Capacity. Counts and catch records supply the Map, logging each catch is the Protocol, and the number of breeders above the minimum is Margin. A sustained design must also allow for seasons when reproduction is lower than expected.',
    ],
    label: 'Fishing season',
    scenarios: ['No fee · 30 caught', 'Fee · still 30 caught', 'Fee · catch falls to 20'],
    outcomes: ['The pond loses 10 fish.', 'The fee raises the cost of fishing. The pond still loses 10 fish.', 'The lower catch matches replenishment. The stock holds steady.'],
    equationLabel: 'Starting stock + new fish − catch = ending stock',
    source: 'EPA Acid Rain Program',
  },
  es: {
    overview: [
      'Kate Meyer define el Coste como la energía metabólica irreducible que se necesita para pasar de un estado a otro.',
      'Pescas un pez más en el estanque del pueblo. Te quedas con el pez y aportas el tiempo y el esfuerzo de pescarlo. Ahora queda un reproductor menos, y quienes dependen del estanque comparten esa pérdida.',
      'El consejo del pueblo puede cobrar una tarifa por pez, lo que añade un coste a la decisión de pescar uno más. Compara tres versiones de la misma temporada. Cada una comienza con 100 peces y suma 20 por reproducción.',
    ],
    application: [
      'El Programa contra la Lluvia Ácida de Estados Unidos exigía que las centrales reguladas tuvieran un derecho de emisión por cada tonelada de dióxido de azufre emitida. Usar ese derecho tenía un coste incluso si la central lo había recibido gratis. Al usarlo, perdía la posibilidad de venderlo o guardarlo para más adelante.',
      'Una central podía usar el derecho o pagar para evitar la emisión y conservarlo. El derecho añade un Coste a la decisión individual. El límite de derechos emitidos es una restricción distinta que fija el Gobernador.',
      'Si una central compra un derecho y sigue emitiendo, la operación cambia quién puede emitir dentro del presupuesto común. Para evaluar las emisiones de un período, cuenta también los derechos guardados de años anteriores.',
    ],
    formal: [
      'Para una temporada, sea S₀ la población inicial, R los peces añadidos por reproducción y H la captura total. La población final es S₁ = S₀ + R − H. Se mantiene cuando H = R y disminuye cuando H > R. La reproducción se mantiene fija en esta comparación.',
      'Para quien pesca, capturar un pez más compensa cuando su valor supera el tiempo y el esfuerzo adicionales más cualquier tarifa. Para el estanque, cada captura resta un pez. La tarifa añade un coste a la decisión de pescar. La pérdida física cambia cuando cambia la captura.',
      'El consejo actúa como Gobernador al fijar la tarifa. La población de peces y su hábitat sostienen la Capacidad. Los recuentos y registros forman el Mapa, registrar cada captura es el Protocolo, y los reproductores por encima del mínimo constituyen el Margen. Un diseño duradero también debe admitir temporadas en que nazcan menos peces de lo previsto.',
    ],
    label: 'Temporada de pesca',
    scenarios: ['Sin tarifa · 30 capturas', 'Con tarifa · siguen siendo 30 capturas', 'Con tarifa · la captura baja a 20'],
    outcomes: ['El estanque pierde 10 peces.', 'La tarifa encarece la pesca. El estanque sigue perdiendo 10 peces.', 'La captura menor iguala la reposición. La población se mantiene.'],
    equationLabel: 'Población inicial + peces nuevos − captura = población final',
    source: 'Programa contra la Lluvia Ácida de la EPA',
  },
  ar: {
    overview: [
      'تعرّف كيت ماير الكلفة بأنها الطاقة الأيضية التي لا يمكن الاستغناء عنها لنقل النظام من حالة إلى أخرى.',
      'تصطاد سمكة أخرى من بركة القرية. تحصل على السمكة وتبذل وقتًا وجهدًا لصيدها. ويقلّ عدد الأسماك القادرة على التكاثر بسمكة واحدة، فيتقاسم الخسارة كل من يعتمد على البركة.',
      'يمكن لمجلس القرية فرض رسم على كل سمكة، فيضيف كلفة إلى قرار صيد سمكة أخرى. قارن ثلاث حالات للموسم نفسه. تبدأ كل حالة بمئة سمكة ويضيف التكاثر عشرين سمكة.',
    ],
    application: [
      'اشترط برنامج الحد من الأمطار الحمضية في الولايات المتحدة أن تحتفظ محطات الكهرباء الخاضعة له بتصريح عن كل طن من ثاني أكسيد الكبريت تطلقه. وكان لاستخدام التصريح كلفة حتى إذا حصلت عليه المحطة مجانًا، إذ تفقد بذلك فرصة بيعه أو ادّخاره.',
      'كان بوسع المحطة استخدام التصريح أو دفع كلفة تجنّب الانبعاث والاحتفاظ به. ويضيف التصريح كلفة إلى القرار الفردي. أما سقف عدد التصاريح الصادرة فهو قيد مستقل يضعه الضابط.',
      'إذا اشترت محطة تصريحًا واستمرت في إطلاق الانبعاثات، فإن الصفقة تغيّر من يمكنه إطلاقها ضمن الحصة المشتركة. وعند تقييم الانبعاثات خلال فترة ما، احسب أيضًا التصاريح المدّخرة من سنوات سابقة.',
    ],
    formal: [
      'ابدأ بعدد الأسماك عند أول الموسم، وأضف ما نتج عن التكاثر واطرح إجمالي الصيد. يبقى العدد ثابتًا عندما يساوي الصيد ما أضافه التكاثر، وينخفض عندما يتجاوزه. وفي هذه المقارنة يظل التكاثر ثابتًا.',
      'يكون صيد سمكة أخرى مجديًا لمن يصطاد عندما تتجاوز قيمتها الوقت والجهد الإضافيين وأي رسم. أما البركة فتفقد سمكة مع كل صيدة. يضيف الرسم كلفة إلى قرار الصيد، وتتغيّر الخسارة المادية حين يتغيّر عدد الأسماك المصيدة.',
      'يعمل المجلس ضابطًا عندما يحدد الرسم. ويدعم مخزون الأسماك وموطنها السعة. ويوفّر التعداد وسجلات الصيد الخريطة، ويشكّل تسجيل كل صيدة البروتوكول، وتمثّل الأسماك القادرة على التكاثر فوق الحد الأدنى الهامش. ويجب أن يراعي التصميم القابل للاستمرار مواسم يقلّ فيها التكاثر عن المتوقع.',
    ],
    label: 'موسم الصيد',
    scenarios: ['بلا رسم · صيد ٣٠ سمكة', 'مع رسم · لا يزال الصيد ٣٠ سمكة', 'مع رسم · ينخفض الصيد إلى ٢٠ سمكة'],
    outcomes: ['تخسر البركة ١٠ أسماك.', 'يزيد الرسم كلفة الصيد، ولا تزال البركة تخسر ١٠ أسماك.', 'يعادل الصيد الأقل ما يضيفه التكاثر. يبقى العدد ثابتًا.'],
    equationLabel: 'العدد في البداية + الأسماك الجديدة − الصيد = العدد في النهاية',
    source: 'برنامج وكالة حماية البيئة للحد من الأمطار الحمضية',
  },
};

for (const [language, {overview, application, formal}] of Object.entries(pondLesson)) {
  locales[language].content ??= {};
  locales[language].content.pond = {overview, application, formal};
}

function createPondSeason(language) {
  const lesson = pondLesson[language];
  const panel = document.createElement('div');
  panel.className = 'lesson-comparison';
  const label = document.createElement('label');
  const select = document.createElement('select');
  lesson.scenarios.forEach((name, index) => select.append(new Option(name, String(index))));
  label.append(lesson.label, select);

  const result = document.createElement('div');
  result.setAttribute('aria-live', 'polite');
  result.setAttribute('aria-atomic', 'true');
  const key = document.createElement('div');
  key.textContent = lesson.equationLabel;
  const balance = document.createElement('div');
  balance.className = 'pond-balance';
  balance.dir = 'ltr';
  const outcome = document.createElement('div');
  const format = new Intl.NumberFormat(language, {useGrouping: false}).format;
  function showSeason() {
    const index = select.selectedIndex;
    const {startingStock, replenishment, catches} = pondSeason;
    const caught = catches[index];
    const endingStock = startingStock + replenishment - caught;
    balance.textContent = format(startingStock) + ' + ' + format(replenishment) +
      ' − ' + format(caught) + ' = ' + format(endingStock);
    outcome.textContent = lesson.outcomes[index];
  }
  select.addEventListener('change', showSeason);
  showSeason();
  result.append(key, balance, outcome);
  panel.append(label, result);
  return panel;
}
