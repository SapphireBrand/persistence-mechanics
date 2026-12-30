const libraryLesson = {
  en: {
    overview: [
      'Kate Meyer defines the Map as “the system’s compressed, predictive map of reality.”',
      'You want to borrow a book. The library catalog says “Available · Shelf B.” You go to Shelf B and find it. The catalog gives you just enough information to choose where to look. It can leave out the color of the cover and the book’s exact position on the shelf.',
      'Now try the same search after a shelving mistake or a move.',
    ],
    application: [
      'Blockbuster’s stores, stock, and rental routines embodied a Map of how customers got movies. That Map had guided where the company put its money and how it served customers. As customers gained other ways to get movies, local stores no longer described the whole market.',
      'Management recognized the shift and tried mail rentals, kiosks, and digital delivery. The company’s understanding could change before its stores, staffing, and sources of revenue could change with it. How quickly could the company update the Map embodied in its operations?',
      'Ask the library’s question at business scale. What does the organization expect customers to do next, and what do customers actually do? The gap tells you where the Map needs another look.',
    ],
    formal: [
      'Start with an action. The reader wants to find a particular copy. A title identifies the work. A call number narrows the search to a shelf or section. Copy status tells the reader whether there should be a copy to find.',
      'Suppose the copy is on one of 32 equally likely shelves. Before consulting the catalog, uncertainty about its shelf is log₂(32) = 5 bits. A correct entry that identifies one shelf removes all five bits of uncertainty about that location. The catalog only has to preserve distinctions that matter for the action.',
      'The calculation assumes the entry still matches the shelves. An incorrect entry can send the reader to a single shelf with great confidence and still waste the trip. Updating records and checking the shelves cost staff time. That is part of the Toll of keeping the Map useful.',
    ],
    labels: ['Search scenario', 'What the catalog says', 'What the reader finds'],
    catalog: 'Available · Shelf B',
    states: [
      ['Ordinary search', 'Book on Shelf B', 'The Map points the reader to the right place.'],
      ['Book shelved by mistake', 'Book missing from Shelf B', 'Protocol failed. Shelf B is still the assigned location. Put the book back where it belongs.'],
      ['Collection moved', 'Book missing from Shelf B', 'The Map is stale. Shelf D is now the assigned location. Update the catalog so it sends readers there.'],
    ],
  },
  es: {
    overview: [
      'Kate Meyer define el Mapa como la representación comprimida y predictiva de la realidad que usa el sistema.',
      'Quieres tomar prestado un libro. El catálogo indica «Disponible · Estante B». Vas al estante B y lo encuentras. El catálogo te da la información necesaria para decidir dónde buscar. Puede omitir el color de la portada y la posición exacta del libro en el estante.',
      'Prueba ahora la misma búsqueda tras un error al colocar el libro o un traslado de la colección.',
    ],
    application: [
      'Las tiendas, las existencias y las rutinas de alquiler de Blockbuster plasmaban un Mapa de cómo conseguían películas sus clientes. Ese Mapa orientaba las inversiones y la atención al público. Cuando surgieron otras formas de conseguir películas, las tiendas locales dejaron de representar todo el mercado.',
      'La dirección reconoció el cambio y probó el alquiler por correo, los quioscos y la distribución digital. Su comprensión podía cambiar más rápido que las tiendas, el personal y las fuentes de ingresos. ¿Con qué rapidez podía actualizar el Mapa plasmado en sus operaciones?',
      'Haz la misma pregunta que en la biblioteca. ¿Qué espera la empresa que hagan sus clientes a continuación y qué hacen en realidad? La diferencia indica dónde conviene revisar el Mapa.',
    ],
    formal: [
      'Parte de una acción. El lector quiere encontrar un ejemplar concreto. El título identifica la obra. La signatura acota la búsqueda a un estante o una sección. El estado del ejemplar indica si debería haber uno disponible.',
      'Supón que el ejemplar está en uno de 32 estantes igualmente probables. Antes de consultar el catálogo, la incertidumbre sobre el estante es de log₂(32) = 5 bits. Una entrada correcta que identifica un estante elimina los cinco bits de incertidumbre sobre la ubicación. Basta con conservar las distinciones relevantes para la acción.',
      'El cálculo supone que la entrada coincide con lo que hay en los estantes. Una entrada errónea puede señalar un único estante con toda seguridad y aun así hacer perder el viaje. Actualizar registros y revisar estantes requiere tiempo del personal. Es parte del Coste de mantener útil el Mapa.',
    ],
    labels: ['Situación de búsqueda', 'Lo que dice el catálogo', 'Lo que encuentra el lector'],
    catalog: 'Disponible · Estante B',
    states: [
      ['Búsqueda habitual', 'El libro está en el estante B', 'El Mapa dirige al lector al lugar correcto.'],
      ['Libro colocado en otro estante por error', 'El libro falta en el estante B', 'Falló el Protocolo. El estante B sigue siendo el lugar asignado. Devuelve el libro a su sitio.'],
      ['Colección trasladada', 'El libro falta en el estante B', 'El Mapa está desactualizado. El lugar asignado es ahora el estante D. Actualiza el catálogo para dirigir allí a los lectores.'],
    ],
  },
  ar: {
    overview: [
      'تعرّف كيت ماير الخريطة بأنها تمثيل النظام المضغوط للواقع الذي يستخدمه للتنبؤ.',
      'تريد استعارة كتاب. يقول فهرس المكتبة «متاح · الرف ب». تذهب إلى الرف ب فتجده. يعطيك الفهرس ما يكفي لتعرف أين تبحث. ويمكنه إغفال لون الغلاف وموضع الكتاب الدقيق على الرف.',
      'جرّب البحث نفسه بعد وضع الكتاب في غير موضعه أو نقل المجموعة.',
    ],
    application: [
      'جسّدت متاجر بلوكباستر ومخزونها وإجراءات التأجير خريطة لكيفية حصول الزبائن على الأفلام. وقد وجّهت الخريطة استثمارات الشركة وطريقة خدمتها للزبائن. وحين ظهرت طرق أخرى للحصول على الأفلام، لم تعد المتاجر المحلية تمثّل السوق بأكملها.',
      'أدركت الإدارة التحوّل وجرّبت التأجير بالبريد والأكشاك والتوزيع الرقمي. كان بإمكانها تغيير فهمها أسرع مما تستطيع تغيير المتاجر والموظفين ومصادر الإيراد. ما السرعة التي كان يمكنها بها تحديث الخريطة المتجسّدة في عملياتها؟',
      'اطرح سؤال المكتبة نفسه على نطاق الشركة. ماذا تتوقع الشركة أن يفعل الزبائن بعد ذلك، وماذا يفعلون بالفعل؟ يبيّن الفرق أين تحتاج الخريطة إلى مراجعة.',
    ],
    formal: [
      'ابدأ بالفعل المطلوب. يريد القارئ العثور على نسخة بعينها. يحدّد العنوان العمل، وتضيّق علامة التصنيف نطاق البحث إلى رف أو قسم، وتبيّن حالة النسخة ما إذا كان من المفترض العثور عليها.',
      'افترض أن النسخة على واحد من ٣٢ رفًا متساوية الاحتمال. قبل الرجوع إلى الفهرس، يبلغ عدم اليقين بشأن الرف خمس بتّات. وحين يحدّد قيد صحيح رفًا واحدًا، يزيل البتّات الخمس من عدم اليقين بشأن الموقع. يكفي أن يحفظ الفهرس الفروق التي تؤثر في الفعل المطلوب.',
      'تفترض الحسبة أن القيد لا يزال يطابق ما على الرفوف. وقد يقود قيد خاطئ القارئ بثقة إلى رف واحد ويضيّع عليه الرحلة. يستغرق تحديث السجلات وفحص الرفوف وقتًا من الموظفين. وهذا جزء من كلفة إبقاء الخريطة صالحة للاستخدام.',
    ],
    labels: ['حالة البحث', 'ما يقوله الفهرس', 'ما يجده القارئ'],
    catalog: 'متاح · الرف ب',
    states: [
      ['بحث عادي', 'الكتاب على الرف ب', 'توجّه الخريطة القارئ إلى المكان الصحيح.'],
      ['وُضع الكتاب على رف آخر بالخطأ', 'الكتاب غير موجود على الرف ب', 'أخفق البروتوكول. الرف ب ما زال المكان المخصّص للكتاب. أعد الكتاب إلى مكانه.'],
      ['نُقلت المجموعة', 'الكتاب غير موجود على الرف ب', 'أصبحت الخريطة قديمة. الرف د هو المكان المخصّص الآن. حدّث الفهرس ليدلّ القرّاء عليه.'],
    ],
  },
};

for (const [language, {overview, application, formal}] of Object.entries(libraryLesson)) {
  locales[language].content ??= {};
  locales[language].content.library = {overview, application, formal};
}

function createLibraryComparison(language) {
  const {labels, catalog, states} = libraryLesson[language];
  const panel = document.createElement('div');
  panel.className = 'lesson-comparison';
  const label = document.createElement('label');
  const select = document.createElement('select');
  states.forEach(([name], index) => select.append(new Option(name, String(index))));
  label.append(labels[0], select);

  const result = document.createElement('div');
  result.setAttribute('aria-live', 'polite');
  result.setAttribute('aria-atomic', 'true');
  const reading = document.createElement('dl');
  reading.className = 'library-reading';
  const values = labels.slice(1).map(text => {
    const group = document.createElement('div');
    const heading = document.createElement('dt');
    heading.textContent = text;
    const value = document.createElement('dd');
    group.append(heading, value);
    reading.append(group);
    return value;
  });
  values[0].textContent = catalog;
  const diagnosis = document.createElement('p');
  diagnosis.className = 'library-diagnosis';
  function showScenario() {
    const [, shelf, explanation] = states[select.selectedIndex];
    values[1].textContent = shelf;
    diagnosis.textContent = explanation;
  }
  select.addEventListener('change', showScenario);
  showScenario();
  result.append(reading, diagnosis);
  panel.append(label, result);
  return panel;
}
