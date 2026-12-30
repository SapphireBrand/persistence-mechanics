const recipeLesson = {
  en: {
    overview: [
      'Kate Meyer defines Protocol as the mechanism that connects Map and Capacity, “converting decision into action.”',
      'A recipe writer sends you “Bake at 180,” meaning 180 °C. Your oven displays Fahrenheit, so you set it to 180 °F. The oven holds the temperature you selected, but the dish can still be underbaked when the timer goes off.',
      'Try adding the unit to the message. With the unit specified, you can convert the instruction and set the same oven to the intended temperature.',
    ],
    application: [
      'Mars Climate Orbiter depended on ground software to report the impulse of small thruster firings. The sending software reported pound-force seconds. The navigation software read the numbers as newton-seconds, the units the interface specified.',
      'A value of 1 meant about 4.45 newton-seconds to the sender and 1 newton-second to the receiver. The mismatch distorted the estimated trajectory and contributed to the loss of the spacecraft in 1999.',
      'The interface already specified the unit. What would have exposed the failure was a check across the handoff: send a known impulse through both programs and verify the physical value the receiver uses. Sending the files more often would repeat the same error.',
    ],
    formal: [
      'A handoff preserves meaning when the receiver’s interpretation recovers the quantity or instruction the sender intended. In this example, 180 °C converts to 356 °F using F = (9/5)C + 32. The unitless message “180” also permits the receiver’s reading of 180 °F, which is about 82 °C.',
      'The Map supplies the intended temperature. The Protocol carries the instruction in a form the cook can interpret. The cook and thermostat implement the Governor by setting and holding the target. Capacity supplies the heat, Toll includes energy and time, and Margin includes time to catch an error before the dish is needed.',
      'This is a fidelity problem: the digits arrive intact, but the intended quantity does not survive. A handoff also has to arrive in time to guide action and carry enough traffic for the job. Here, adding a unit and checking the conversion fixes fidelity. A faster oven merely reaches the wrong setting sooner.',
    ],
    labels: ['Writer’s target', 'Recipe says', 'Cook sets'],
    toggle: 'Include the unit in the recipe',
    messages: ['Bake at 180', 'Bake at 180 °C'],
    outcomes: ['The oven holds about 82 °C, well below the intended temperature.', 'The oven holds the intended 180 °C.'],
    source: 'NASA mishap investigation',
  },
  es: {
    overview: [
      'Kate Meyer define el Protocolo como el mecanismo de transmisión que une la dirección del Mapa con la capacidad de actuar y convierte la decisión en acción.',
      'Alguien te envía una receta que dice «Hornea a 180», queriendo decir 180 °C. Tu horno muestra grados Fahrenheit, así que lo ajustas a 180 °F. El horno mantiene la temperatura elegida, pero el plato puede seguir sin hacerse cuando suene el temporizador.',
      'Prueba a añadir la unidad al mensaje. Con la unidad indicada puedes convertir la instrucción y ajustar el mismo horno a la temperatura prevista.',
    ],
    application: [
      'Mars Climate Orbiter dependía de un programa en tierra que comunicaba el impulso de pequeños encendidos de los propulsores. El programa emisor usaba libras-fuerza segundo. El programa de navegación interpretaba los valores en newtons segundo, la unidad especificada en la interfaz.',
      'Un valor de 1 significaba aproximadamente 4,45 newtons segundo para el emisor y 1 newton segundo para el receptor. La discrepancia alteró la trayectoria estimada y contribuyó a la pérdida de la nave en 1999.',
      'La interfaz ya especificaba la unidad. Una comprobación de extremo a extremo habría revelado el fallo: pasar un impulso conocido por ambos programas y verificar el valor físico que usa el receptor. Enviar los archivos con mayor frecuencia habría repetido el mismo error.',
    ],
    formal: [
      'Una transferencia conserva el significado cuando el receptor interpreta la magnitud o instrucción prevista por el emisor. En este ejemplo, 180 °C equivalen a 356 °F según F = (9/5)C + 32. El mensaje «180» sin unidad también permite leer 180 °F, que son unos 82 °C.',
      'El Mapa aporta la temperatura prevista. El Protocolo lleva una instrucción que el cocinero puede interpretar. El cocinero y el termostato actúan como Gobernador al fijar y mantener la temperatura. La Capacidad aporta calor, el Coste incluye energía y tiempo, y el Margen incluye tiempo para detectar un error antes de servir.',
      'Aquí falla la fidelidad: las cifras llegan intactas, pero se pierde la magnitud prevista. Una transferencia también debe llegar a tiempo para orientar la acción y tener suficiente capacidad para el volumen de mensajes. Aquí, añadir la unidad y comprobar la conversión resuelve el problema de fidelidad. Un horno más rápido solo alcanza antes la temperatura equivocada.',
    ],
    labels: ['Temperatura prevista', 'La receta dice', 'Ajuste del horno'],
    toggle: 'Incluir la unidad en la receta',
    messages: ['Hornea a 180', 'Hornea a 180 °C'],
    outcomes: ['El horno mantiene unos 82 °C, muy por debajo de la temperatura prevista.', 'El horno mantiene los 180 °C previstos.'],
    source: 'Investigación del accidente por la NASA',
  },
  ar: {
    overview: [
      'تعرّف كيت ماير البروتوكول بأنه آلية النقل التي تربط التوجيه الذي تقدّمه الخريطة بالقدرة على العمل، فتحوّل القرار إلى فعل.',
      'يرسل إليك كاتب الوصفة «اخبز على ١٨٠»، ويقصد ١٨٠ درجة مئوية. يعرض فرنك درجات فهرنهايت، فتضبطه على ١٨٠ درجة فهرنهايت. يحافظ الفرن على الدرجة التي اخترتها، لكن الطعام قد يبقى غير ناضج حين ينتهي الوقت.',
      'جرّب إضافة الوحدة إلى الرسالة. عندما تُذكر الوحدة، يمكنك تحويل الدرجة وضبط الفرن نفسه على درجة الحرارة المقصودة.',
    ],
    application: [
      'اعتمد مسبار مارس كلايمت أوربيتر على برامج أرضية للإبلاغ عن الدفع الناتج عن تشغيل المحرّكات الصغيرة. أرسل البرنامج القيم بوحدة رطل قوة·ثانية. وقرأها برنامج الملاحة بوحدة نيوتن·ثانية، وهي الوحدة المحدّدة في الواجهة.',
      'عنت القيمة ١ نحو ٤٫٤٥ نيوتن·ثانية عند المرسل ونيوتن·ثانية واحدة عند المستقبل. شوّه الاختلاف تقدير المسار وأسهم في فقدان المسبار عام ١٩٩٩.',
      'كانت الواجهة تحدّد الوحدة بالفعل. وكان من شأن اختبار التسليم بين البرنامجين أن يكشف الخلل: مرّر قيمة دفع معلومة عبرهما وتحقّق من القيمة الفيزيائية التي يستخدمها المستقبِل. وكان إرسال الملفات بوتيرة أعلى سيكرّر الخطأ نفسه.',
    ],
    formal: [
      'يحفظ التسليم المعنى عندما يستعيد المستقبِل الكمية أو التعليمات التي قصدها المرسِل. في هذا المثال، تعادل ١٨٠ درجة مئوية ٣٥٦ درجة فهرنهايت. أما الرسالة «١٨٠» بلا وحدة فتسمح بقراءتها على أنها ١٨٠ درجة فهرنهايت، أي نحو ٨٢ درجة مئوية.',
      'تعطي الخريطة درجة الحرارة المقصودة. وينقل البروتوكول التعليمات بصيغة يستطيع الطاهي تفسيرها. ويؤدي الطاهي ومنظّم الحرارة دور الضابط بتحديد الدرجة والحفاظ عليها. وتوفّر السعة الحرارة، وتشمل الكلفة الطاقة والوقت، ويشمل الهامش فرصة اكتشاف الخطأ قبل موعد تقديم الطعام.',
      'المشكلة هنا في أمانة النقل: تصل الأرقام سليمة لكن الكمية المقصودة تتغيّر. ويجب أيضًا أن تصل التعليمات في الوقت الملائم وأن تتّسع القناة للرسائل المطلوبة. هنا تعالج إضافة الوحدة والتحقق من التحويل مشكلة أمانة النقل. أما الفرن الأسرع فيصل إلى الدرجة الخاطئة في وقت أقصر.',
    ],
    labels: ['الدرجة المقصودة', 'ما تقوله الوصفة', 'ضبط الفرن'],
    toggle: 'أضف الوحدة إلى الوصفة',
    messages: ['اخبز على ١٨٠', 'اخبز على ١٨٠ درجة مئوية'],
    outcomes: ['يحافظ الفرن على نحو ٨٢ درجة مئوية، وهي أقل بكثير من الدرجة المقصودة.', 'يحافظ الفرن على الدرجة المقصودة، ١٨٠ درجة مئوية.'],
    source: 'تحقيق ناسا في الحادث',
  },
};

for (const [language, {overview, application, formal}] of Object.entries(recipeLesson)) {
  locales[language].content ??= {};
  locales[language].content.recipe = {overview, application, formal};
}

function createRecipeHandoff(language) {
  const lesson = recipeLesson[language];
  const panel = document.createElement('div');
  panel.className = 'recipe-handoff';
  const label = document.createElement('label');
  const toggle = document.createElement('input');
  toggle.type = 'checkbox';
  label.append(toggle, ' ', lesson.toggle);

  const result = document.createElement('div');
  result.setAttribute('aria-live', 'polite');
  result.setAttribute('aria-atomic', 'true');
  const readings = document.createElement('dl');
  readings.className = 'recipe-readings';
  const values = lesson.labels.map(text => {
    const group = document.createElement('div');
    const heading = document.createElement('dt');
    heading.textContent = text;
    const value = document.createElement('dd');
    group.append(heading, value);
    readings.append(group);
    return value;
  });
  const explanation = document.createElement('p');
  explanation.className = 'recipe-result';
  const celsius = 180;
  const fahrenheit = celsius * 9 / 5 + 32;
  const units = new Intl.NumberFormat(language, {style: 'unit', unit: 'celsius'});
  const ovenUnits = new Intl.NumberFormat(language, {style: 'unit', unit: 'fahrenheit'});
  values[0].textContent = units.format(celsius);
  function showHandoff() {
    const state = Number(toggle.checked);
    values[1].textContent = lesson.messages[state];
    values[2].textContent = ovenUnits.format(toggle.checked ? fahrenheit : celsius);
    explanation.textContent = lesson.outcomes[state];
  }
  toggle.addEventListener('change', showHandoff);
  showHandoff();
  result.append(readings, explanation);
  panel.append(label, result);
  return panel;
}
