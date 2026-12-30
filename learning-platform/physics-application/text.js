const physicsApplicationText = {};

function createPhysicsApplication(paper, section) {
  const root = document.createElement('section');
  root.className = 'physics-application';
  const firstPage = paper.data[section][0][0];
  const source = document.createElement('p');
  source.className = 'physics-paper-source';
  source.append(link(
    'Kate Lenore Meyer · Paper ' + paper.number + ' (original PDF)',
    '../' + paper.file + '#page=' + firstPage,
  ));
  const content = document.createElement('div');
  // These files contain local, editable HTML and native MathML.
  content.innerHTML = physicsApplicationText[paper.prefix.slice(0, -1)][section];
  root.append(source, content);
  return root;
}
