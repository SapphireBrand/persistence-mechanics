const substrateLesson = {
  en: {
    overview: [
      'Before a system can act, it needs a medium in which to exist. Think of a digital archive. Its Capacity includes the equipment and resources it can put to work. Its Map tells it how to identify and locate a record. The computing and storage infrastructure it runs on is its substrate. That infrastructure sets hard limits, including how much power can be delivered and how quickly a record can be copied. An improved Protocol can make better use of those limits.',
      'The archive also illustrates partitioned persistence. It is made of subsystems that accept, preserve, and retrieve records. Each can be understood through its own six pillars and the interfaces it shares with the others. Ask what the archive is made of and you get those subsystems. Ask what it is based on and you get the infrastructure that lets them operate. That infrastructure is itself a persistent system.',
      'Follow “based on” down far enough and you reach a question we will return to later. What is the bottom of the hierarchy? In Meyer’s physics proposal, it is the quantum vacuum. With no deeper substrate to supply a clock, storage, or a way to carry information, the vacuum has to account for these itself. That makes its position at the bottom a clue to its properties.',
    ],
    application: [
      'Imagine moving an archive from a room of magnetic tapes to networked storage. The archive has to preserve which records it holds, how they are identified, and whether each copy is intact. Compare the two substrates using four questions.',
      'Maximum energy throughput. How much power can the installation supply to its drives, servers, and cooling equipment at once?',
      'Maximum information processing rate. How fast can the installation read, check, and transfer records? A better schedule may remove idle time, but the drives and network still set limits.',
      'Minimum structural complexity. What machinery and information must the archive maintain to retrieve the right record and check its integrity? A tape archive needs a way to identify the cartridge and locate the record on it. Networked storage has different requirements for addressing and checking copies.',
      'Physical decay rate. How quickly does the medium degrade, and how often must the archive check or refresh copies to preserve them?',
      'The choice of substrate shapes all six pillars. Moving the archive can change the Map of where records are, the Protocol for retrieving them, the Toll of each operation, and how much Margin is available during a failure. If the records and indexes depend on a reader that is becoming obsolete, the archive may be unable to move before that reader fails. This is substrate lock-in. The practical question is whether the archive has enough time, equipment, and spare capacity to migrate while keeping its records intact.',
    ],
    formal: [
      'Meyer calls the enabling medium the Metabolic Substrate. Describe its limits under stated operating conditions: maximum energy throughput (CAPₘₐₓ), maximum information processing rate (Cₘₐₓ), minimum structural complexity for a specified function (Kₘᵢₙ), and the medium’s physical decay rate. The first two are ceilings, the third is a floor, and the fourth governs how quickly the medium degrades. The lifetime of the system also depends on what it can repair, renew, or migrate.',
      'A system is based on a substrate when its persistence depends on states or operations the substrate provides through an interface. An implementation can change if it still meets the interface requirements. At the fundamental level, Meyer assumes a common substrate with no deeper one. This closure condition constrains where state, conservation, and causal order can come from.',
      'The speed of light offers a preview. It limits how fast a causal influence can propagate in vacuum. Meyer interprets this as a limit set by the vacuum substrate. Propagation speed and information throughput measure different things. The shared idea is that each medium constrains what can be transmitted and how quickly.',
    ],
  },
  es: {
    overview: [
      'Antes de actuar, un sistema necesita un medio en el que existir. Pensemos en un archivo digital. Su Capacidad comprende los equipos y recursos que puede poner a trabajar. Su Mapa indica cómo identificar y localizar cada registro. Su sustrato es la infraestructura informática y de almacenamiento en la que funciona. Esa infraestructura fija límites, como la potencia disponible o la velocidad a la que puede copiarse un registro. Un Protocolo mejor puede aprovecharlos mejor.',
      'El archivo también ilustra la persistencia particionada. Está compuesto por subsistemas que reciben, conservan y recuperan registros. Cada uno se puede entender a partir de sus propios seis pilares y de las interfaces que comparte con los demás. Si preguntas de qué está hecho el archivo, encuentras esos subsistemas. Si preguntas en qué se basa, encuentras la infraestructura que les permite funcionar. Esa infraestructura es también un sistema persistente.',
      'Al seguir la relación «se basa en», llegamos a una pregunta que retomaremos más adelante. ¿Dónde termina la jerarquía? En la propuesta física de Meyer, acaba en el vacío cuántico. Al carecer de un sustrato más profundo que le proporcione un reloj, memoria o un medio para transmitir información, el vacío debe dar cuenta de todo ello por sí mismo. Su posición en la base da una pista sobre sus propiedades.',
    ],
    application: [
      'Imagina que trasladas un archivo de cintas magnéticas a un sistema de almacenamiento en red. Hay que preservar qué registros contiene, cómo se identifican y si cada copia está intacta. Compara los dos sustratos con cuatro preguntas.',
      'Flujo máximo de energía. ¿Cuánta potencia puede suministrar la instalación a la vez a las unidades, los servidores y la refrigeración?',
      'Tasa máxima de procesamiento de información. ¿Con qué rapidez se pueden leer, comprobar y transferir los registros? Una mejor planificación puede reducir los tiempos muertos, pero las unidades y la red siguen fijando límites.',
      'Complejidad estructural mínima. ¿Qué equipos e información hacen falta para recuperar el registro correcto y comprobar su integridad? Las cintas exigen identificar el cartucho y localizar el registro en él. El almacenamiento en red tiene otros requisitos de direccionamiento y verificación.',
      'Tasa de degradación física. ¿Con qué rapidez se deteriora el medio y con qué frecuencia hay que comprobar o renovar las copias?',
      'La elección del sustrato condiciona los seis pilares. El traslado puede cambiar el Mapa de los registros, el Protocolo para recuperarlos, el Coste de cada operación y el Margen disponible ante un fallo. Si los registros y los índices dependen de un lector obsoleto, quizá no sea posible trasladar el archivo antes de que falle. Es un caso de dependencia del sustrato. La pregunta práctica es si hay tiempo, equipos y capacidad de reserva suficientes para migrar y conservar intactos los registros.',
    ],
    formal: [
      'Meyer llama Sustrato Metabólico al medio que permite funcionar al sistema. Describe sus límites para unas condiciones de operación dadas: flujo máximo de energía (CAPₘₐₓ), tasa máxima de procesamiento de información (Cₘₐₓ), complejidad estructural mínima para una función dada (Kₘᵢₙ) y tasa de degradación física del medio. Los dos primeros son máximos, el tercero es un mínimo y el cuarto indica con qué rapidez se deteriora el medio. La vida del sistema también depende de lo que pueda reparar, renovar o trasladar.',
      'Un sistema se basa en un sustrato cuando su persistencia depende de estados u operaciones que este proporciona mediante una interfaz. La implementación puede cambiar si sigue cumpliendo los requisitos de la interfaz. En el nivel fundamental, Meyer supone un sustrato común sin uno más profundo. Esta condición de cierre restringe de dónde pueden provenir el estado, la conservación y el orden causal.',
      'La velocidad de la luz ofrece un adelanto. Limita la rapidez con que puede propagarse una influencia causal en el vacío. Meyer interpreta este límite como una condición que impone el sustrato del vacío. La velocidad de propagación y la tasa de procesamiento de información miden cosas distintas. La idea común es que cada medio acota lo que se puede transmitir y con qué rapidez.',
    ],
  },
  ar: {
    overview: [
      'يحتاج النظام إلى وسط يوجد فيه قبل أن يتمكّن من العمل. لنأخذ أرشيفًا رقميًا. تشمل سعته المعدات والموارد التي يستطيع استخدامها، وتحدّد خريطته كيفية التعرّف على السجل والعثور عليه. أما ركيزته فهي بنية الحوسبة والتخزين التي يعمل عليها. وتفرض هذه البنية حدودًا صارمة على القدرة الكهربائية المتاحة وسرعة نسخ السجلات مثلًا. ويمكن لبروتوكول أفضل أن يحسن العمل ضمن تلك الحدود.',
      'يوضّح الأرشيف أيضًا الاستمرار القائم على أنظمة فرعية. فهو يتكوّن من أنظمة تستقبل السجلات وتحفظها وتسترجعها. ويمكن فهم كل منها من خلال ركائزه الست والواجهات التي يتشاركها مع غيره. فإذا سألت ممّ يتكوّن الأرشيف وجدت هذه الأنظمة الفرعية، وإذا سألت على ماذا يقوم وجدت البنية التي تتيح لها العمل. وتلك البنية نفسها نظام مستمر.',
      'إذا واصلت تتبّع علاقة «يقوم على»، وصلت إلى سؤال سنعود إليه لاحقًا. أين ينتهي هذا التسلسل؟ في اقتراح ماير الفيزيائي، ينتهي عند الفراغ الكمومي. ومع غياب ركيزة أعمق توفّر ساعة أو ذاكرة أو وسيلة لنقل المعلومات، يجب أن يفسّر الفراغ هذه الأمور بنفسه. وهكذا يساعد موقعه في قاع التسلسل على فهم خصائصه.',
    ],
    application: [
      'تخيّل نقل أرشيف من أشرطة مغناطيسية إلى تخزين شبكي. يجب أن يحافظ الأرشيف على مجموعة سجلاته وطريقة التعرف عليها وسلامة كل نسخة. قارن بين الركيزتين بأربعة أسئلة.',
      'أقصى معدل لتدفق الطاقة. ما القدرة الكهربائية التي تستطيع المنشأة إمداد وحدات التخزين والخوادم وأجهزة التبريد بها في الوقت نفسه؟',
      'أقصى معدل لمعالجة المعلومات. ما سرعة قراءة السجلات والتحقق منها ونقلها؟ قد تقلّل الجدولة الأفضل أوقات الانتظار، لكن الوحدات والشبكة تظل تفرض حدودًا.',
      'أدنى تعقيد بنيوي. ما المعدات والمعلومات اللازمة لاسترجاع السجل الصحيح والتحقق من سلامته؟ يتطلّب الأرشيف الشريطي تحديد الخرطوشة ثم تحديد موقع السجل عليها. وللتخزين الشبكي متطلبات مختلفة لعنونة السجلات وفحص النسخ.',
      'معدل التدهور المادي. ما سرعة تدهور الوسط، وكم مرة يحتاج الأرشيف إلى فحص النسخ أو تجديدها؟',
      'يؤثّر اختيار الركيزة في الركائز الست. فقد يغيّر نقل الأرشيف خريطة مواقع السجلات وبروتوكول الاسترجاع وكلفة كل عملية والهامش المتاح عند حدوث عطل. وإذا اعتمدت السجلات وفهارسها على قارئ بات متقادمًا، فقد يتعذّر نقلها قبل تعطّله. هذا هو الارتهان للركيزة. والسؤال العملي هو هل يتوفر الوقت والمعدات والسعة الاحتياطية الكافية للانتقال مع حفظ سلامة السجلات.',
    ],
    formal: [
      'تسمّي ماير الوسط الذي يتيح للنظام العمل الركيزة الأيضية. صف حدودها في ظروف تشغيل محدّدة: أقصى معدل لتدفق الطاقة، وأقصى معدل لمعالجة المعلومات، وأدنى تعقيد بنيوي لأداء وظيفة محدّدة، ومعدل التدهور المادي للوسط. الأولان حدّان أعلى، والثالث حد أدنى، والرابع يصف سرعة تدهور الوسط. ويعتمد عمر النظام أيضًا على ما يستطيع إصلاحه أو تجديده أو نقله.',
      'يقوم النظام على ركيزة عندما يعتمد استمراره على حالات أو عمليات توفّرها عبر واجهة. ويمكن تغيير طريقة التنفيذ ما دامت تلبّي متطلبات الواجهة. وفي المستوى الأساسي تفترض ماير ركيزة مشتركة لا تقوم على ركيزة أعمق. ويقيّد شرط الانغلاق هذا مصادر الحالة والحفظ والترتيب السببي.',
      'تمنحنا سرعة الضوء لمحة عن الفكرة. فهي تحدّ من سرعة انتشار التأثير السببي في الفراغ. وتفسّر ماير هذا الحد بوصفه قيدًا تفرضه ركيزة الفراغ. وتقيس سرعة الانتشار ومعدل معالجة المعلومات شيئين مختلفين. والفكرة المشتركة هي أن لكل وسط حدودًا لما يمكن أن ينقله وللسرعة التي ينقله بها.',
    ],
  },
};

for (const [language, content] of Object.entries(substrateLesson)) {
  locales[language].content ??= {};
  locales[language].content.substrate = content;
}
