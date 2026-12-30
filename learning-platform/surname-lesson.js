const surnameLesson = {
  en: {
    overview: [
      'A father gives his surname to his son. Both carry it for years. When the father dies, his son still uses the name and can pass it on. We’re following one family with a father-to-son convention. Each person is a carrier, and the name is the pattern that crosses generations.',
      'At each handoff, someone receives an inherited name and begins using it. Family records can preserve the spelling and show who received it from whom. Two unrelated families can use the same spelling. To see whether this family’s surname persists, follow the handoffs between its carriers.',
    ],
    application: [
      'Imagine two branches of a family are in a position to pass on the surname. The family keeps its records in every scenario. What changes when one branch passes on the name, both do, or neither does?',
      'Now follow the last carrier. If nobody receives the surname, the last carrier may still use it for decades. When that person dies, the records can still tell the story of the earlier handoffs.',
    ],
    formal: [
      'Represent each carrier as a vertex in a directed graph. Draw an arrow from u to v when v receives the surname through a family naming handoff from u. A path through successive generations records continuity of transmission. Matching spellings alone give no evidence of an arrow. Several branches can carry the same lineage forward.',
      'At time t, let C(t) count living carriers and let H(t) count naming handoffs during the interval that follows. Let L(t) count departures from the living carrier population. If each handoff adds one distinct carrier and all gains enter through a handoff, then C(t + 1) = C(t) + H(t) − L(t). C(t) measures the stock of carriers. H(t) measures new transmission over an interval. A generation can produce no new carriers while some current carriers are still alive.',
      'Margin depends on how many branches can make the next handoff. In a simplified family with b ≥ 1 branches that can each pass on the surname independently, up to b − 1 may miss that handoff while at least one branch carries the name forward. If all branches rely on the same naming decision, one change can affect them together.',
      'The records can preserve evidence of the graph after living carrier count falls to zero. The continued existence of that evidence, current use of the name, and a new naming handoff are three distinct observations.',
    ],
    caption: 'Naming handoffs across generations',
    generations: ['First generation', 'Second generation', 'Third generation'],
    carriers: ['The father carries the surname.', 'His son receives the name and carries it.', 'The son passes the name to his own child.'],
    handoff: 'Each arrow is a naming handoff. Family records can preserve evidence of all three carriers and how they are connected.',
    pillars: [
      'Family members carry the name and can give it to a new generation.',
      'Memory and records preserve the name, its spelling, and the history of its handoffs.',
      'The family gives the child the surname, records it, and uses it in everyday life.',
      'The family’s naming convention and decisions determine which surname gets passed on.',
      'Each handoff takes a naming decision and the effort of recording and using the name.',
      'Multiple branches can pass on the same name even if one branch stops doing so.',
    ],
    choice: 'What happens in the family?',
    scenarios: ['Both branches pass on the name', 'One branch passes it on', 'Neither branch passes it on', 'The last carrier dies'],
    measures: ['Naming handoff', 'Living use', 'Family records'],
    records: 'The name and its history remain recorded.',
    outcomes: [
      ['Both branches continue the lineage.', 'New and earlier carriers can use the name at the same time.'],
      ['One branch continues the lineage.', 'New carriers use the name in the branch that passed it on.'],
      ['Nobody in the next generation receives it.', 'The last carrier still uses the name.'],
      ['No new carrier received the name.', 'Nobody in this lineage still uses the name.'],
    ],
  },
  es: {
    overview: [
      'Un padre da su apellido a su hijo. Ambos lo llevan durante años. Cuando el padre muere, su hijo sigue usando el apellido y puede transmitirlo. Seguimos a una familia que acostumbra transmitirlo de padre a hijo. Cada persona es portadora y el apellido es el patrón que pasa de una generación a otra.',
      'En cada transmisión, alguien recibe un apellido heredado y empieza a usarlo. Los registros familiares pueden conservar su escritura y mostrar quién lo recibió de quién. Dos familias sin parentesco pueden escribirlo igual. Para saber si perdura en esta familia, hay que seguir las transmisiones entre sus portadores.',
    ],
    application: [
      'Imagina que dos ramas de una familia pueden transmitir el apellido. La familia conserva sus registros en todos los casos. ¿Qué cambia cuando lo transmite una rama, cuando lo transmiten ambas o cuando no lo transmite ninguna?',
      'Sigue ahora al último portador. Si nadie recibe el apellido, esa persona puede seguir usándolo durante décadas. Cuando muera, los registros todavía pueden contar la historia de las transmisiones anteriores.',
    ],
    formal: [
      'Representa a cada portador como un vértice en un grafo dirigido. Traza una flecha de u a v cuando v recibe el apellido de u mediante una transmisión familiar. Un camino por generaciones sucesivas registra la continuidad de la transmisión. La coincidencia de escritura, por sí sola, no demuestra que exista una flecha. Varias ramas pueden dar continuidad al mismo linaje.',
      'En el momento t, sea C(t) el número de portadores vivos y H(t) el número de transmisiones durante el intervalo siguiente. Sea L(t) el número de personas que dejan de formar parte de los portadores vivos. Si cada transmisión añade un solo portador distinto y toda incorporación ocurre por transmisión, entonces C(t + 1) = C(t) + H(t) − L(t). C(t) mide cuántos portadores hay. H(t) mide las nuevas transmisiones de un intervalo. Puede haber portadores vivos aunque una generación no produzca nuevos portadores.',
      'El Margen depende de cuántas ramas pueden realizar la siguiente transmisión. En una familia simplificada con b ≥ 1 ramas que pueden transmitir el apellido de forma independiente, hasta b − 1 pueden dejar de hacerlo y al menos una puede continuar. Si todas dependen de la misma decisión sobre el nombre, un solo cambio puede afectarlas a la vez.',
      'Los registros pueden conservar evidencia del grafo después de que el número de portadores vivos llegue a cero. La conservación de esa evidencia, el uso actual del apellido y una nueva transmisión son tres observaciones distintas.',
    ],
    caption: 'Cómo pasa el apellido de una generación a otra',
    generations: ['Primera generación', 'Segunda generación', 'Tercera generación'],
    carriers: ['El padre lleva el apellido.', 'Su hijo recibe el apellido y lo lleva.', 'El hijo transmite el apellido a su propio hijo.'],
    handoff: 'Cada flecha es una transmisión. Los registros familiares pueden dar constancia de los tres portadores y de cómo se vinculan.',
    pillars: [
      'Los miembros de la familia llevan el apellido y pueden dárselo a una nueva generación.',
      'La memoria y los registros conservan el apellido, su escritura y la historia de su transmisión.',
      'La familia da el apellido al niño, lo registra y lo usa en la vida cotidiana.',
      'La convención y las decisiones familiares determinan qué apellido se transmite.',
      'Cada transmisión requiere una decisión y el esfuerzo de registrar y usar el apellido.',
      'Varias ramas pueden transmitir el mismo apellido aunque una deje de hacerlo.',
    ],
    choice: '¿Qué ocurre en la familia?',
    scenarios: ['Ambas ramas transmiten el apellido', 'Una rama lo transmite', 'Ninguna rama lo transmite', 'Muere el último portador'],
    measures: ['Transmisión del apellido', 'Uso entre personas vivas', 'Registros familiares'],
    records: 'El apellido y su historia siguen registrados.',
    outcomes: [
      ['Ambas ramas dan continuidad al linaje.', 'Los portadores nuevos y anteriores pueden usar el apellido al mismo tiempo.'],
      ['Una rama da continuidad al linaje.', 'Hay nuevos portadores en la rama que transmitió el apellido.'],
      ['Nadie de la siguiente generación lo recibe.', 'El último portador sigue usando el apellido.'],
      ['Ningún nuevo portador recibió el apellido.', 'Ya nadie de este linaje usa el apellido.'],
    ],
  },
  ar: {
    overview: [
      'ينقل أب اسم عائلته إلى ابنه. ويحمل الاثنان الاسم سنواتٍ عدّة. بعد وفاة الأب، يظلّ الابن يستعمل الاسم ويستطيع نقله إلى غيره. نتابع هنا عائلة جرت عادتها على نقل الاسم من الأب إلى الابن. كلّ شخص حامل للاسم، والاسم هو النمط الذي ينتقل عبر الأجيال.',
      'عند كلّ انتقال، يتلقّى شخص اسمًا موروثًا ويبدأ باستعماله. ويمكن لسجلّات العائلة أن تحفظ كتابة الاسم وتبيّن ممّن تلقّاه كلّ حامل. وقد تتطابق كتابة الاسم لدى عائلتين لا قرابة بينهما. لمعرفة إن كان الاسم يستمرّ في هذه العائلة، نتتبّع انتقاله بين حامليه.',
    ],
    application: [
      'تخيّل أنّ فرعين من عائلة يستطيعان نقل اسمها إلى الجيل التالي. وتحتفظ العائلة بسجلّاتها في كلّ الحالات. ما الذي يتغيّر عندما ينقل الاسم فرع واحد أو الفرعان أو لا ينقله أيّ منهما؟',
      'تابع الآن آخر حامل للاسم. إذا لم يتلقّه أحد، فقد يواصل هذا الشخص استعماله عقودًا. وبعد وفاته، تظلّ السجلّات قادرة على رواية تاريخ انتقال الاسم.',
    ],
    formal: [
      'مثّل كلّ حامل للاسم بعقدة في رسم بياني موجّه. ارسم سهمًا من u إلى v عندما يتلقّى v الاسم من u وفق تقليد التسمية العائلي. ويمثّل المسار عبر أجيال متعاقبة استمرار انتقال الاسم. وتطابق كتابة الاسم وحده لا يدلّ على وجود سهم. وقد تواصل عدّة فروع نقل الاسم ضمن السلالة نفسها.',
      'عند الزمن t، ليكن C(t) عدد حاملي الاسم الأحياء، وH(t) عدد مرّات انتقال الاسم في الفترة التالية، وL(t) عدد من يخرجون من مجموعة الحاملين الأحياء. إذا أضاف كلّ انتقال حاملًا جديدًا واحدًا وكان الانتقال هو السبيل الوحيد للانضمام، فإنّ \u2066C(t + 1) = C(t) + H(t) − L(t)\u2069. يقيس C(t) عدد الحاملين، ويقيس H(t) الانتقالات الجديدة في الفترة. وقد يبقى حاملون أحياء فيما يمرّ جيل كامل من دون إضافة حامل جديد.',
      'يتوقّف الهامش على عدد الفروع القادرة على نقل الاسم في المرحلة التالية. إذا أمكن لكلّ فرع من \u2066b ≥ 1\u2069 فروع أن ينقل الاسم على نحو مستقلّ، فيمكن لما يصل إلى \u2066b − 1\u2069 فرعًا أن يتوقّف ويبقى فرع واحد على الأقلّ يواصل النقل. وإذا اعتمدت الفروع كلّها على قرار التسمية نفسه، فقد يؤثّر فيها تغيير واحد معًا.',
      'تستطيع السجلّات حفظ أدلّة على الرسم البياني حتى بعد أن يصبح عدد الحاملين الأحياء صفرًا. بقاء الأدلّة، واستعمال الاسم حاليًّا، وانتقاله إلى حامل جديد ثلاث ملاحظات مختلفة.',
    ],
    caption: 'انتقال الاسم عبر الأجيال',
    generations: ['الجيل الأول', 'الجيل الثاني', 'الجيل الثالث'],
    carriers: ['يحمل الأب اسم العائلة.', 'يتلقّى ابنه الاسم ويحمله.', 'ينقل الابن الاسم إلى طفله.'],
    handoff: 'يمثّل كلّ سهم انتقالًا للاسم. ويمكن لسجلّات العائلة أن توثّق الحاملين الثلاثة وكيف يرتبطون.',
    pillars: [
      'يحمل أفراد العائلة الاسم ويستطيعون نقله إلى جيل جديد.',
      'تحفظ الذاكرة والسجلّات الاسم وطريقة كتابته وتاريخ انتقاله.',
      'تمنح العائلة الطفل اسمها وتُسجّله وتستعمله في الحياة اليومية.',
      'يحدّد تقليد التسمية وقرارات العائلة أيّ اسم ينتقل.',
      'يتطلّب كلّ انتقال قرار تسمية وجهدًا في تسجيل الاسم واستعماله.',
      'تستطيع عدّة فروع نقل الاسم نفسه حتى إذا توقّف أحدها.',
    ],
    choice: 'ماذا يحدث في العائلة؟',
    scenarios: ['ينقل الفرعان الاسم', 'ينقل الاسم فرع واحد', 'لا ينقل أيّ فرع الاسم', 'يتوفّى آخر حامل للاسم'],
    measures: ['انتقال الاسم', 'استعمال الاسم بين الأحياء', 'سجلّات العائلة'],
    records: 'يبقى الاسم وتاريخه موثّقَين.',
    outcomes: [
      ['يواصل الفرعان نقل الاسم في السلالة.', 'يمكن للحاملين الجدد والسابقين استعمال الاسم في الوقت نفسه.'],
      ['يواصل فرع واحد نقل الاسم في السلالة.', 'يستعمل حاملون جدد الاسم في الفرع الذي نقله.'],
      ['لا يتلقّى أحد في الجيل التالي الاسم.', 'لا يزال آخر حامل يستعمل الاسم.'],
      ['لم يتلقّ الاسم حامل جديد.', 'لم يعد أحد في هذه السلالة يستعمل الاسم.'],
    ],
  },
};

for (const [locale, {overview, application, formal}] of Object.entries(surnameLesson)) {
  locales[locale].content ??= {};
  locales[locale].content.surname = {overview, application, formal};
}

function createSurnameFigure(locale, depth) {
  const lesson = surnameLesson[locale];
  const make = (tag, text = '') => Object.assign(document.createElement(tag), {textContent: text});

  if (depth === 'overview') {
    const figure = make('figure');
    figure.className = 'lesson-loop-figure';
    const lineage = make('dl');
    lineage.className = 'lesson-loop surname-lineage';
    lesson.generations.forEach((generation, index) => {
      const card = make('div');
      card.append(make('dt', generation), make('dd', lesson.carriers[index]));
      lineage.append(card);
    });
    const handoff = make('p', lesson.handoff);
    handoff.className = 'lesson-loop-feedback';
    const pillars = make('dl');
    pillars.className = 'lesson-loop-support';
    lesson.pillars.forEach((description, index) => {
      const card = make('div');
      card.append(make('dt', pillarGlossary[locale][index]), make('dd', description));
      pillars.append(card);
    });
    figure.append(make('figcaption', lesson.caption), lineage, handoff, pillars);
    return figure;
  }

  const section = make('div');
  section.className = 'lesson-comparison';
  const label = make('label', lesson.choice);
  const select = make('select');
  lesson.scenarios.forEach((scenario, index) => select.append(new Option(scenario, String(index))));
  label.append(select);
  const results = make('dl');
  results.className = 'lesson-loop-support';
  results.setAttribute('aria-live', 'polite');
  results.setAttribute('aria-atomic', 'true');
  const values = lesson.measures.map(text => {
    const card = make('div');
    const value = make('dd');
    card.append(make('dt', text), value);
    results.append(card);
    return value;
  });
  values[2].textContent = lesson.records;
  function showScenario() {
    const [handoff, use] = lesson.outcomes[select.selectedIndex];
    values[0].textContent = handoff;
    values[1].textContent = use;
  }
  select.addEventListener('change', showScenario);
  showScenario();
  section.append(label, results);
  return section;
}
