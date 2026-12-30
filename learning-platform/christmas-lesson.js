const christmasLesson = {
  en: {
    overview: [
      'A family takes turns hosting Christmas dinner. A congregation teaches a song to new singers. A town adds a gathering of its own. The people, places, and customs change, and each year people can still recognize and take part in Christmas.',
      'What persists is a recurring observance that people can pass on. Calendars and stories help people recognize it. Gatherings give newcomers a chance to learn how to take part. Some of those newcomers will eventually teach the customs or host the next gathering.',
    ],
    application: [
      'What would happen if Santa skipped the Macy’s Thanksgiving Day Parade? His arrival is the customary finale. Imagine that the rest of the parade goes ahead and families and congregations still observe Christmas.',
      'Before you choose what to track, ask which of these traditions depends on Santa arriving at this particular parade.',
    ],
    formal: [
      'Choose a community, a season t, and what counts as an observance. Let O(t) = 1 if the community holds at least one observance it recognizes as Christmas in season t. Let T(t) = 1 if at least one group can carry the practice into the next season, including people who know how to take part and the means to gather.',
      'O(t) and T(t) answer different questions. O(t) records what happened this season. T(t) records whether a way to continue remains available. A gathering can be canceled while people retain the knowledge and means to hold it next year. A gathering can also go ahead without anyone ready to take over.',
      'In a simplified case with n groups that can each carry the observance on their own, one group is sufficient for T(t) = 1. Up to n − 1 can become unavailable while a viable route remains. If the groups depend on the same venue, host, or resource, that shared dependency can reduce the effective Margin.',
      'Apply a separate criterion to each boundary. Did Santa arrive? Did the parade take place? Did the community observe and pass on Christmas? The criteria can yield different answers in the same season.',
    ],
    caption: 'How the observance carries forward',
    pillars: [
      'Hosts, congregations, and organizers bring people, spaces, and materials together.',
      'Calendars, stories, songs, and remembered customs tell people when to gather and what the observance means.',
      'People invite, gather, sing, worship, give gifts, and teach newcomers how to take part.',
      'Households, congregations, and organizers decide which customs to keep or adapt.',
      'Each celebration takes preparation, time, effort, and materials.',
      'Other hosts, venues, and gatherings can carry the observance when one is unavailable.',
    ],
    handoff: 'Some of the people who learn a custom this year will be able to organize or teach it next year.',
    choice: 'What are you tracking?',
    boundaries: ['Santa’s arrival', 'The parade', 'Christmas'],
    outcomes: [
      'The customary Santa finale is missed this year.',
      'The parade takes place with a different ending.',
      'Christmas continues through other observances, where people can still take part and pass on the customs.',
    ],
    source: 'Macy’s · Santa at the Thanksgiving Day Parade finale',
  },
  es: {
    overview: [
      'Una familia se turna para organizar la cena de Navidad. Una congregación enseña una canción a nuevos cantantes. Una localidad organiza su propio encuentro. Cambian las personas, los lugares y las costumbres, y cada año se sigue reconociendo y celebrando la Navidad.',
      'Lo que perdura es una celebración recurrente que puede transmitirse. Los calendarios y los relatos ayudan a reconocerla. En las reuniones, quienes llegan por primera vez aprenden a participar. Más adelante, algunos enseñarán esas costumbres u organizarán el siguiente encuentro.',
    ],
    application: [
      '¿Qué pasaría si Papá Noel faltara al desfile de Acción de Gracias de Macy’s? Su llegada es el cierre habitual. Imagina que el resto del desfile se celebra y que las familias y congregaciones siguen celebrando la Navidad.',
      'Antes de elegir qué quieres seguir, pregúntate cuál de estas tradiciones depende de que Papá Noel llegue a este desfile en particular.',
    ],
    formal: [
      'Elige una comunidad, una temporada t y un criterio para reconocer una celebración. Sea O(t) = 1 si la comunidad realiza al menos una celebración que reconoce como Navidad en la temporada t. Sea T(t) = 1 si al menos un grupo puede transmitir la práctica a la siguiente temporada, con personas que saben participar y medios para reunirse.',
      'O(t) y T(t) responden a preguntas distintas. O(t) registra lo que ocurrió esta temporada. T(t) indica si queda una forma de continuar. Una reunión puede cancelarse aunque se conserven el conocimiento y los medios para realizarla el próximo año. También puede celebrarse sin que haya nadie preparado para tomar el relevo.',
      'En un caso simplificado con n grupos capaces de mantener la celebración por sí solos, basta un grupo para que T(t) = 1. Hasta n − 1 pueden quedar fuera y aún queda una vía viable. Si los grupos dependen del mismo lugar, anfitrión o recurso, esa dependencia compartida puede reducir el Margen efectivo.',
      'Aplica un criterio distinto a cada límite del sistema. ¿Llegó Papá Noel? ¿Se celebró el desfile? ¿La comunidad celebró y transmitió la Navidad? Los criterios pueden dar respuestas distintas en la misma temporada.',
    ],
    caption: 'Cómo se transmite la celebración',
    pillars: [
      'Anfitriones, congregaciones y organizadores reúnen a las personas y consiguen espacios y materiales.',
      'Calendarios, relatos, canciones y costumbres indican cuándo reunirse y qué significa la celebración.',
      'Las personas invitan, se reúnen, cantan, celebran oficios, dan regalos y enseñan a participar.',
      'Hogares, congregaciones y organizadores deciden qué costumbres conservar o adaptar.',
      'Cada celebración requiere preparación, tiempo, esfuerzo y materiales.',
      'Otros anfitriones, lugares y encuentros pueden mantener la celebración cuando uno falla.',
    ],
    handoff: 'Algunas de las personas que aprenden una costumbre este año podrán organizarla o enseñarla el próximo.',
    choice: '¿Qué quieres seguir?',
    boundaries: ['La llegada de Papá Noel', 'El desfile', 'La Navidad'],
    outcomes: [
      'Este año falta el cierre habitual con Papá Noel.',
      'El desfile se celebra con un final distinto.',
      'La Navidad continúa mediante otras celebraciones en las que aún se puede participar y transmitir las costumbres.',
    ],
    source: 'Macy’s · Papá Noel en el cierre del desfile de Acción de Gracias',
  },
  ar: {
    overview: [
      'يتناوب أفراد أسرة على استضافة عشاء عيد الميلاد. وتعلّم جماعة كنسية ترنيمة لمغنّين جدد. وتضيف بلدة لقاءً خاصًّا بها. يتغيّر الأشخاص والأماكن والعادات، ومع ذلك يظلّ الناس يتعرّفون على عيد الميلاد ويشاركون فيه كلّ عام.',
      'ما يستمرّ هو احتفال متكرّر يستطيع الناس نقله إلى غيرهم. تساعد التقاويم والقصص على التعرّف عليه. وتتيح اللقاءات للمشاركين الجدد تعلّم كيف يشاركون. وقد يعلّم بعضهم العادات لاحقًا أو يستضيف اللقاء التالي.',
    ],
    application: [
      'ماذا يحدث لو غاب بابا نويل عن موكب عيد الشكر الذي تنظّمه ميسيز؟ وصوله هو الفقرة الختامية المعتادة. تخيّل أنّ بقية الموكب أقيمت، وأنّ العائلات والجماعات الكنسية واصلت الاحتفال بعيد الميلاد.',
      'قبل اختيار ما تريد تتبّعه، اسأل أيًّا من هذه التقاليد يعتمد على وصول بابا نويل إلى هذا الموكب تحديدًا.',
    ],
    formal: [
      'حدّد جماعةً وموسمًا t ومعيارًا للاحتفال. لتكن \u2066O(t) = 1\u2069 إذا أقامت الجماعة في ذلك الموسم احتفالًا واحدًا على الأقلّ تتعرّف عليه بوصفه احتفالًا بعيد الميلاد. ولتكن \u2066T(t) = 1\u2069 إذا استطاعت مجموعة واحدة على الأقلّ نقل الممارسة إلى الموسم التالي، بوجود أشخاص يعرفون كيف يشاركون ووسائل تتيح الاجتماع.',
      'تجيب O(t) وT(t) عن سؤالين مختلفين. تسجّل الأولى ما حدث هذا الموسم، وتبيّن الثانية هل بقيت وسيلة للاستمرار. قد يُلغى لقاء وتبقى لدى الناس المعرفة والوسائل لإقامته العام المقبل. وقد يُقام لقاء من دون أن يكون أحد مستعدًّا لتولّي تنظيمه لاحقًا.',
      'في حالة مبسّطة فيها n مجموعات تستطيع كلّ منها مواصلة الاحتفال وحدها، تكفي مجموعة واحدة لكي تكون \u2066T(t) = 1\u2069. ويمكن أن تتعذّر مشاركة ما يصل إلى \u2066n − 1\u2069 من المجموعات مع بقاء مسار ممكن. وإذا اعتمدت المجموعات على المكان أو المضيف أو المورد نفسه، فقد يقلّل هذا الاعتماد المشترك الهامش الفعلي.',
      'طبّق معيارًا مستقلًّا على كلّ نطاق. هل وصل بابا نويل؟ هل أُقيم الموكب؟ هل احتفلت الجماعة بعيد الميلاد ونقلت عاداته؟ قد تختلف الإجابات في الموسم نفسه.',
    ],
    caption: 'كيف ينتقل الاحتفال إلى العام التالي',
    pillars: [
      'يجمع المضيفون والجماعات الكنسية والمنظّمون المشاركين ويوفّرون الأماكن والمواد.',
      'تبيّن التقاويم والقصص والأغاني والعادات متى يجتمع الناس وما معنى الاحتفال لديهم.',
      'يدعو الناس بعضهم بعضًا ويجتمعون ويغنّون ويؤدّون الشعائر ويتبادلون الهدايا ويعلّمون القادمين الجدد كيف يشاركون.',
      'تقرّر الأسر والجماعات الكنسية والمنظّمون أيّ العادات يحافظون عليها وأيّها يكيّفونها.',
      'يتطلّب كلّ احتفال استعدادًا ووقتًا وجهدًا ومواد.',
      'يمكن لمضيفين وأماكن ولقاءات أخرى مواصلة الاحتفال عند تعذّر أحدها.',
    ],
    handoff: 'سيتمكّن بعض من يتعلّمون عادةً هذا العام من تنظيمها أو تعليمها في العام المقبل.',
    choice: 'ماذا تريد أن تتتبّع؟',
    boundaries: ['وصول بابا نويل', 'الموكب', 'عيد الميلاد'],
    outcomes: [
      'تغيب فقرة بابا نويل الختامية المعتادة هذا العام.',
      'يُقام الموكب بنهاية مختلفة.',
      'يستمرّ عيد الميلاد عبر احتفالات أخرى يستطيع الناس المشاركة فيها ونقل عاداتها.',
    ],
    source: 'ميسيز · بابا نويل في ختام موكب عيد الشكر',
  },
};

for (const [language, {overview, application, formal}] of Object.entries(christmasLesson)) {
  locales[language].content ??= {};
  locales[language].content.christmas = {overview, application, formal};
}

function createChristmasFigure(language, depth) {
  const lesson = christmasLesson[language];
  const make = (tag, text = '') => Object.assign(document.createElement(tag), {textContent: text});

  if (depth === 'overview') {
    const figure = make('figure');
    figure.className = 'lesson-loop-figure';
    const loop = make('dl');
    loop.className = 'lesson-loop';
    const support = make('dl');
    support.className = 'lesson-loop-support';
    for (const index of [0, 1, 3, 2, 4, 5]) {
      const card = make('div');
      card.append(make('dt', pillarGlossary[language][index]), make('dd', lesson.pillars[index]));
      (index < 4 ? loop : support).append(card);
    }
    const handoff = make('p', lesson.handoff);
    handoff.className = 'lesson-loop-feedback';
    figure.append(make('figcaption', lesson.caption), loop, handoff, support);
    return figure;
  }

  const section = make('div');
  section.className = 'lesson-comparison';
  const label = make('label', lesson.choice);
  const select = make('select');
  lesson.boundaries.forEach((boundary, index) => select.append(new Option(boundary, String(index))));
  label.append(select);
  const outcome = make('p');
  outcome.setAttribute('aria-live', 'polite');
  function showBoundary() {
    outcome.textContent = lesson.outcomes[select.selectedIndex];
  }
  select.addEventListener('change', showBoundary);
  showBoundary();
  const citation = make('p');
  citation.append(link(lesson.source, 'https://www.macysinc.com/newsroom/news/news-details/2025/Macys-Kicks-off-100-Days-to-Christmas/default.aspx'));
  section.append(label, outcome, citation);
  return section;
}
