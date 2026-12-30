const dnaLesson = {
  en: {
    overview: [
      'A DNA sequence can outlast the molecule that carried it. Earlier we followed an enzyme’s chain, shape, and function. Here we follow the same information through a lineage of new molecules.',
      'Start with two paired strands of DNA. When a cell copies them, the two strands separate. Each serves as a template for a new complementary strand. If the copying is accurate, both resulting molecules carry the original sequence information. Each has one strand from the starting molecule and one new strand.',
      'The original pairing has ended. Its strands now belong to separate molecules. Later descendants can carry the same sequence even after both original strands are gone.',
    ],
    application: [
      'Imagine following a particular stretch of DNA for several generations. The original molecule has come apart and both original strands are gone. Ask what persisted in each of these cases.',
    ],
    formal: [
      'Define the boundary around the copying system. A readable DNA template and molecular building blocks enter at its interfaces. Completed copies leave. Here a faithful copy matches the starting sequence across the region we are tracking.',
      'Let F(g) count the faithful descendant molecules present in generation g. In this example, the sequence persists if F(g) ≥ 1 at every observed generation. Each faithful copy beyond the first is Margin against losing a copy. The amount of protection depends on whether a disturbance can damage several copies together.',
      'The six pillars below describe the copying system and the sequence lineage it supports. The DNA supplies the template. Cellular machinery performs the copying.',
    ],
    caption: 'One paired molecule becomes two',
    strands: ['Original strand A', 'Original strand B', 'New strand A', 'New strand B'],
    duplexes: ['Starting molecule', 'Daughter molecule 1', 'Daughter molecule 2'],
    trials: [
      ['One descendant still matches the original sequence', 'The sequence persists in that branch, even if another descendant carries a copying error.'],
      ['Every surviving descendant differs in the tracked region', 'The lineage of molecules continues, and the original sequence is absent.'],
      ['Two faithful copies survive and one is lost', 'The sequence still has a carrier. The second faithful copy supplied Margin against that loss.'],
    ],
    pillars: [
      'Cellular copying machinery can read a template and build a new strand.',
      'The order of bases in the template embodies the information to be carried forward.',
      'Complementary pairing connects the template to the strand being made.',
      'Base selection, proofreading, and repair limit which errors persist in copies.',
      'Making and checking copies takes molecular resources and time.',
      'Additional faithful copies let the lineage absorb the loss of a carrier.',
    ],
    source: 'Meselson and Stahl’s experiment on DNA replication',
  },
  es: {
    overview: [
      'Una secuencia de ADN puede perdurar más que la molécula que la portaba. Antes seguimos la cadena, la forma y la función de una enzima. Ahora seguimos la misma información a través de un linaje de moléculas nuevas.',
      'Empieza con dos hebras de ADN emparejadas. Cuando una célula las copia, las hebras se separan. Cada una sirve de molde para una hebra complementaria nueva. Si la copia es fiel, las dos moléculas resultantes portan la información de la secuencia original. Cada una tiene una hebra de la molécula inicial y otra nueva.',
      'El emparejamiento original ha terminado. Sus hebras pertenecen ahora a moléculas distintas. Las descendientes pueden portar la misma secuencia incluso después de que desaparezcan las dos hebras originales.',
    ],
    application: [
      'Imagina que sigues un tramo de ADN durante varias generaciones. La molécula inicial se ha separado y sus dos hebras originales han desaparecido. Pregúntate qué perdura en cada caso.',
    ],
    formal: [
      'Define el límite del sistema de copia. Un molde de ADN legible y los componentes moleculares entran por sus interfaces. Las copias terminadas salen. Aquí una copia fiel coincide con la secuencia inicial en la región que seguimos.',
      'Sea F(g) el número de moléculas descendientes fieles en la generación g. En este ejemplo, la secuencia perdura si F(g) ≥ 1 en todas las generaciones observadas. Cada copia fiel adicional aporta Margen frente a la pérdida de una copia. La protección depende de si una perturbación puede dañar varias copias a la vez.',
      'Los seis pilares siguientes describen el sistema de copia y el linaje de secuencias que sostiene. El ADN aporta el molde. La maquinaria celular realiza la copia.',
    ],
    caption: 'Una molécula de dos hebras da lugar a dos',
    strands: ['Hebra original A', 'Hebra original B', 'Hebra nueva A', 'Hebra nueva B'],
    duplexes: ['Molécula inicial', 'Molécula hija 1', 'Molécula hija 2'],
    trials: [
      ['Una descendiente aún coincide con la secuencia original', 'La secuencia perdura en esa rama, aunque otra descendiente tenga un error de copia.'],
      ['Todas las descendientes difieren en la región observada', 'El linaje de moléculas continúa y la secuencia original está ausente.'],
      ['Sobreviven dos copias fieles y se pierde una', 'La secuencia conserva una portadora. La segunda copia fiel aportaba Margen frente a esa pérdida.'],
    ],
    pillars: [
      'La maquinaria celular de copia puede leer un molde y construir una hebra nueva.',
      'El orden de las bases del molde contiene la información que se transmite.',
      'El emparejamiento complementario conecta el molde con la hebra que se está formando.',
      'La selección de bases, la corrección y la reparación limitan los errores que perduran en las copias.',
      'Crear y comprobar copias consume recursos moleculares y tiempo.',
      'Las copias fieles adicionales permiten al linaje soportar la pérdida de una portadora.',
    ],
    source: 'Experimento de Meselson y Stahl sobre la replicación del ADN',
  },
  ar: {
    overview: [
      'قد يستمر تسلسل الحمض النووي بعد زوال الجزيء الذي حمله. تتبّعنا سابقًا سلسلة الإنزيم وشكله ووظيفته. ونتتبّع هنا المعلومات نفسها عبر سلالة من الجزيئات الجديدة.',
      'ابدأ بشريطين متزاوجين من الحمض النووي. عندما تنسخهما الخلية، ينفصل الشريطان ويعمل كل منهما قالبًا لشريط مكمّل جديد. وإذا كان النسخ دقيقًا، يحمل الجزيئان الناتجان معلومات التسلسل الأصلي. ويضمّ كل واحد شريطًا من الجزيء الأول وشريطًا جديدًا.',
      'انتهى التزاوج الأصلي، وأصبح الشريطان جزءًا من جزيئين منفصلين. ويمكن للجزيئات المتحدّرة أن تحمل التسلسل نفسه حتى بعد زوال الشريطين الأصليين.',
    ],
    application: [
      'تخيّل أنك تتبّع مقطعًا من الحمض النووي عبر أجيال عدّة. انفصل الجزيء الأول وزال شريطاه الأصليان. اسأل عمّا يستمر في كل حالة.',
    ],
    formal: [
      'حدّد حدود نظام النسخ. يدخل عبر واجهاته قالب مقروء من الحمض النووي ومكوّنات جزيئية، وتخرج منه النسخ المكتملة. وتُعدّ النسخة مطابقة هنا إذا وافقت التسلسل الأصلي في المقطع الذي نتتبّعه.',
      'نعدّ الجزيئات المتحدّرة المطابقة في كل جيل. ويستمر التسلسل في هذا المثال حين توجد نسخة مطابقة واحدة على الأقل في كل جيل من الأجيال المرصودة. كل نسخة مطابقة إضافية تمنح هامشًا في حال فقدان إحدى النسخ. ويتوقّف مقدار الحماية على إمكان تضرّر نسخ عدّة في اضطراب واحد.',
      'تصف الركائز الست أدناه نظام النسخ وسلالة التسلسل التي يدعمها. يقدّم الحمض النووي القالب، وتنفّذ الآليات الخلوية عملية النسخ.',
    ],
    caption: 'من جزيء مزدوج واحد إلى جزيئين',
    strands: ['الشريط الأصلي أ', 'الشريط الأصلي ب', 'الشريط الجديد أ', 'الشريط الجديد ب'],
    duplexes: ['الجزيء الأول', 'الجزيء الابن ١', 'الجزيء الابن ٢'],
    trials: [
      ['ما زالت نسخة متحَدّرة تطابق التسلسل الأصلي', 'يستمر التسلسل في ذلك الفرع حتى لو احتوت نسخة متحَدّرة أخرى على خطأ في النسخ.'],
      ['تختلف كل النسخ المتحدّرة الباقية في المقطع الذي نتتبّعه', 'تستمر سلالة الجزيئات ويغيب التسلسل الأصلي.'],
      ['تبقى نسختان مطابقتان ثم تضيع إحداهما', 'يظلّ للتسلسل حامل. وقد أتاحت النسخة المطابقة الثانية هامشًا في مواجهة هذا الفقد.'],
    ],
    pillars: [
      'تستطيع آليات النسخ الخلوية قراءة قالب وبناء شريط جديد.',
      'يجسّد ترتيب القواعد في القالب المعلومات التي ستنتقل إلى النسخ.',
      'يربط التزاوج التكاملي القالب بالشريط الذي يتكوّن.',
      'يحدّ اختيار القواعد والتدقيق والإصلاح من الأخطاء التي تبقى في النسخ.',
      'يتطلّب صنع النسخ وفحصها موارد جزيئية ووقتًا.',
      'تسمح النسخ المطابقة الإضافية للسلالة بتحمّل فقدان أحد حوامل التسلسل.',
    ],
    source: 'تجربة ميسلسون وستال عن تضاعف الحمض النووي',
  },
};

for (const [language, {overview, application, formal}] of Object.entries(dnaLesson)) {
  locales[language].content ??= {};
  locales[language].content.dna = {overview, application, formal};
}

function createDnaFigure(language, depth) {
  const lesson = dnaLesson[language];
  const make = (tag, text = '') => Object.assign(document.createElement(tag), {textContent: text});
  const section = make(depth === 'overview' ? 'figure' : 'div');
  section.className = 'dna-figure';

  if (depth === 'overview') {
    const makeDuplex = (title, strandIndices) => {
      const duplex = make('div');
      duplex.className = 'dna-duplex';
      duplex.append(make('strong', title));
      for (const index of strandIndices) {
        const strand = make('span', lesson.strands[index]);
        strand.className = 'dna-strand';
        if (index >= 2) strand.dataset.new = '';
        duplex.append(strand);
      }
      return duplex;
    };
    const arrow = make('div', '↓');
    arrow.className = 'dna-copy-arrow';
    arrow.setAttribute('aria-hidden', 'true');
    const branches = make('div');
    branches.className = 'dna-branches';
    branches.append(makeDuplex(lesson.duplexes[1], [0, 3]), makeDuplex(lesson.duplexes[2], [2, 1]));
    section.append(make('figcaption', lesson.caption), makeDuplex(lesson.duplexes[0], [0, 1]), arrow, branches);
  } else if (depth === 'application') {
    for (const [prompt, answer] of lesson.trials) {
      const details = make('details');
      details.append(make('summary', prompt), make('p', answer));
      section.append(details);
    }
  } else {
    const pillars = make('dl');
    pillarGlossary[language].forEach((pillar, index) =>
      pillars.append(make('dt', pillar), make('dd', lesson.pillars[index])));
    const citation = make('p');
    citation.append(link(lesson.source, 'https://pmc.ncbi.nlm.nih.gov/articles/PMC528642/'));
    section.append(pillars, citation);
  }
  return section;
}
