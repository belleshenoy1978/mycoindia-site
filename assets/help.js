/* Help chat (user, 11 Dec 2026: "add the help chat to mycoindia.org"). Free and self-contained: a question is
   matched by keywords against the answers below (taken from the journal's own pages), in the browser. Nothing is
   sent anywhere and nothing is stored. To add or correct an answer, edit FAQ below and push.
   Each entry: id, roles ("author reviewer editor"), q (the question), keys (other words people use), a (HTML). */
(function () {
  var EMAIL = "contact.mycoindia@gmail.com";
  var AG = "/about-mycoindia/author-guidelines", EP = "/about-mycoindia/editorial-processes";
  var TEMPLATE = "https://docs.google.com/document/d/1OWRBOSQmqtojbhFIzHWGFQ5QLb6LIISo/edit?usp=sharing";
  var mail = '<a href="mailto:' + EMAIL + '">' + EMAIL + '</a>';
  var FAQ = [
    { id: "howsubmit", roles: "author", q: "How do I submit a manuscript?",
      keys: "submit submission send manuscript paper article upload how where portal system",
      a: "Email your manuscript to " + mail + ". Prepare it with the <a href=\"" + TEMPLATE + "\" target=\"_blank\" rel=\"noopener\">MycoIndia Manuscript Template</a> " +
         "and the <a href=\"" + AG + "\">Author Guidelines</a>, and go through the <a href=\"" + AG + "#final-submission-checklist\">final submission checklist</a> first. " +
         "Manuscripts sent to individual editors may be redirected to this address." },
    { id: "documents", roles: "author", q: "What should a complete submission include?",
      keys: "documents files include cover letter required checklist needed attach attachments contribution declaration",
      a: "A cover letter, the complete manuscript, figures and tables (embedded or separate), references, supplementary material where applicable, " +
         "a statement of each author's contribution, a declaration of conflicts of interest, and funding, data availability and ethical or permit statements where they apply. " +
         "See <a href=\"" + EP + "#required-documents\">Required documents</a>." },
    { id: "template", roles: "author", q: "Is there a manuscript template?",
      keys: "template format formatting style word docx prepare layout",
      a: "Yes. Use the <a href=\"" + TEMPLATE + "\" target=\"_blank\" rel=\"noopener\">MycoIndia Manuscript Template</a>. Manuscripts must follow the journal style at first submission; " +
         "those that do not may be returned for correction before evaluation. See <a href=\"" + EP + "#initial-submission-format\">Initial submission format</a>." },
    { id: "format", roles: "author", q: "How should the manuscript be formatted (font, spacing, margins)?",
      keys: "font size spacing margin line numbers page numbering word file times new roman double a4",
      a: "An editable Word file (.doc or .docx), A4, margins of at least 2.54 cm, Times New Roman 12 point, double-spaced throughout, " +
         "continuous line numbers and page numbers. Scientific names in italics, e.g. <i>Aspergillus niger</i>. See <a href=\"" + AG + "#general-formatting\">General formatting</a>." },
    { id: "italics", roles: "author", q: "How should I write scientific names?",
      keys: "italic italics scientific name names latin genus species fungal binomial nomenclature",
      a: "In italics, following taxonomic conventions, e.g. <i>Aspergillus niger</i>. " +
         "See <a href=\"" + AG + "#general-formatting\">General formatting</a> and, for new names, <a href=\"" + AG + "#taxonomic-manuscripts\">Taxonomic manuscripts</a>." },
    { id: "types", roles: "author", q: "What article types can I submit?",
      keys: "article types categories research review short communication case study opinion perspective book kind",
      a: "Research Article, Review Article (normally by invitation; send the Editorial Office a proposal first), Case Study, Short Communication, " +
         "Opinion or Perspective Article, and Book Review. See <a href=\"" + AG + "#types-of-submissions\">Types of submissions</a>." },
    { id: "scope", roles: "author", q: "What topics does MycoIndia publish?",
      keys: "scope topics subject aims fungi india suitable fit relevant lichens marine",
      a: "Fungi, with particular emphasis on the fungal diversity of India and the Indian subcontinent: diversity, taxonomy, systematics and phylogeny, new taxa, " +
         "DNA barcoding, ecology, metabolites, lichens, mycorrhizal, marine, freshwater, soil and airborne fungi, conservation, ethnomycology and methods. " +
         "Studies from neighbouring regions with clear relevance to Indian mycology may be considered. See <a href=\"/about-mycoindia/journal-information\">Journal information</a>." },
    { id: "fees", roles: "author", q: "Are there any charges to publish (APC)?",
      keys: "fee fees charge charges apc cost price pay payment free money article processing diamond",
      a: "No. MycoIndia is Diamond Open Access: no article processing, submission or publication fees. Articles are free to read as soon as they are published." },
    { id: "licence", roles: "author", q: "Who keeps the copyright, and what is the licence?",
      keys: "copyright licence license cc by reuse open access rights",
      a: "Authors keep the copyright. Articles are published under the Creative Commons Attribution 4.0 licence (CC BY 4.0), which allows reuse with credit to the authors and source." },
    { id: "abstract", roles: "author", q: "How long can the abstract be, and how many keywords?",
      keys: "abstract words length limit keywords key words number summary",
      a: "An abstract of no more than 300 words, without references, and about five keywords that do not repeat words in the title. " +
         "See <a href=\"" + AG + "#abstract\">Abstract</a> and <a href=\"" + AG + "#keywords\">Keywords</a>." },
    { id: "references", roles: "author", q: "Which reference style should I use?",
      keys: "reference references citation citations style apa cite bibliography format",
      a: "APA 7th edition (author-date), e.g. (Sharma, 2022), (Kumar &amp; Patel, 2023), (Verma et al., 2021). Every citation must be in the reference list and vice versa; " +
         "give DOIs when available. See <a href=\"" + AG + "#references\">References</a>." },
    { id: "figures", roles: "author", q: "What are the requirements for figures and tables?",
      keys: "figure figures image images photo resolution dpi table tables plate scale bar",
      a: "Photographs at about 300 dpi, panels labelled A, B, C…, scale bars on microscopic and macroscopic images, numbered in citation order. " +
         "Tables as editable text, not images. Figures can be embedded for review; separate high-quality files may be requested after acceptance. " +
         "See <a href=\"" + AG + "#figures\">Figures</a> and <a href=\"" + AG + "#tables\">Tables</a>." },
    { id: "taxonomy", roles: "author", q: "What do I need for a new species or taxonomic paper?",
      keys: "new species taxon taxa taxonomy description holotype voucher herbarium culture registration mycobank index fungorum etymology nomenclature",
      a: "Detailed descriptions, locality and habitat, voucher and herbarium accession numbers, living culture and DNA sequence accession numbers, molecular phylogenetic evidence, " +
         "illustrations, etymology, comparison notes, and registration identifiers for new names (registered before publication). Deposit type material in a recognised collection. " +
         "See <a href=\"" + AG + "#taxonomic-manuscripts\">Taxonomic manuscripts</a>." },
    { id: "sequences", roles: "author", q: "Do I need to deposit DNA sequences?",
      keys: "dna sequence sequences genbank ena ddbj accession numbers alignment phylogeny data deposit",
      a: "Yes. Deposit new sequences in GenBank, ENA or DDBJ and give the accession numbers before final publication. Alignments and trees are encouraged in public repositories. " +
         "See <a href=\"" + AG + "#molecular-sequence-data\">Molecular sequence data</a>." },
    { id: "review", roles: "author reviewer editor", q: "How does peer review work?",
      keys: "peer review process blind single reviewers how many handling editor stages assessment",
      a: "Single-blind: reviewers know the authors, authors do not know the reviewers. After an initial editorial check, a Handling Editor invites at least two independent reviewers. " +
         "The Editor-in-Chief, Managing Editor or another senior editor then decides: accept, minor revision, major revision or reject. " +
         "See <a href=\"" + EP + "#peer-review-process\">Peer review process</a>." },
    { id: "time", roles: "author", q: "How long does review take? How do I check my manuscript's status?",
      keys: "time long how weeks status decision update when waiting delay progress track manuscript heard news",
      a: "The journal aims for a first decision in about 8–10 weeks. If you have had no update about 60 days after submission, email " + mail +
         " with the manuscript number or title in the subject line." },
    { id: "revise", roles: "author", q: "How do I submit a revised manuscript?",
      keys: "revise revision revised resubmit resubmission response reviewers point by point changes minor major extension deadline",
      a: "Send the revised manuscript with a point-by-point response to every comment, the changes clearly marked, and reasons for any suggestion not followed, " +
         "by the date in the decision letter. To ask for more time, email the Editorial Office before the deadline. See <a href=\"" + EP + "#author-revisions\">Author revisions</a>." },
    { id: "publish", roles: "author", q: "What happens after acceptance? When is it published?",
      keys: "accepted acceptance proof proofs publish published publication online issue when production",
      a: "You will receive page proofs to check (names, affiliations, figures, typing errors) and return in time; scientific changes are not normally allowed at proof stage. " +
         "MycoIndia publishes continuously: each article goes online as soon as it is ready, without waiting for an issue. See <a href=\"/articles\">Articles</a>." },
    { id: "plagiarism", roles: "author", q: "Is my manuscript checked for plagiarism? Can I use AI tools?",
      keys: "plagiarism similarity check originality duplicate ai artificial intelligence chatgpt tools",
      a: "Submissions may be screened with similarity-checking software. Authors are fully responsible for everything submitted, including text or figures made with AI-assisted tools. " +
         "See <a href=\"" + AG + "#plagiarism-and-originality\">Plagiarism and originality</a> and <a href=\"" + AG + "#use-of-artificial-intelligence-tools\">Use of AI tools</a>." },
    { id: "rev-how", roles: "reviewer", q: "What should I check before accepting a review invitation?",
      keys: "reviewer invitation accept decline expertise conflict interest deadline review",
      a: "Accept only if the manuscript is within your expertise, you have no conflict of interest, and you can meet the deadline; otherwise decline promptly so another reviewer can be invited. " +
         "See the <a href=\"/about-mycoindia/guidelines-for-reviewers\">Guidelines for reviewers</a>." },
    { id: "rev-report", roles: "reviewer", q: "What should my review report contain?",
      keys: "report comments recommendation write review criteria evaluate confidential",
      a: "Constructive comments for the authors, confidential comments to the editor where needed, and a recommendation (accept, minor or major revision, reject). " +
         "Consider originality, methods, data, taxonomy and nomenclature, figures and citations. Recommendations are advisory; the editors decide. " +
         "See <a href=\"" + EP + "#4-reviewer-evaluation\">Reviewer evaluation</a>." },
    { id: "rev-conf", roles: "reviewer", q: "Is the manuscript confidential? Will my name be published?",
      keys: "confidential confidentiality share name anonymous identity disclose",
      a: "Yes, treat the manuscript as confidential. Reviewer names are kept from authors and are acknowledged only with your explicit consent. " +
         "See <a href=\"" + EP + "#reviewer-confidentiality\">Reviewer confidentiality</a>." },
    { id: "ed-role", roles: "editor", q: "What does a Handling Editor do?",
      keys: "handling editor role duties invite reviewers recommendation editor board",
      a: "The Handling Editor finds suitable reviewers (normally at least two), evaluates their reports and sends a recommendation; the final decision is made by a senior editor. " +
         "Declare any conflict of interest. See the <a href=\"/about-mycoindia/guidelines-for-editors\">Guidelines for editors</a>." },
    { id: "ed-own", roles: "editor", q: "Can editors submit their own manuscripts?",
      keys: "editor own manuscript board member submit preferential",
      a: "Yes, with no preferential treatment: the manuscript is handled by an independent editor, and the submitting editor takes no part in its review or decision. " +
         "See <a href=\"" + EP + "#manuscripts-submitted-by-editors-or-editorial-board-members\">Manuscripts by editors</a>." },
    { id: "join", roles: "reviewer editor", q: "How can I become a reviewer or join the editorial board?",
      keys: "become reviewer join editorial board volunteer member editor",
      a: "Email the Editorial Office at " + mail + " with your areas of expertise and a short CV or profile link. See the current <a href=\"/editorial-board\">Editorial board</a>." },
    { id: "appeal", roles: "author", q: "How do I appeal a decision or make a complaint?",
      keys: "appeal complaint complain reject rejection decision unfair reconsider",
      a: "Write to the Editorial Office at " + mail + " explaining your reasons. See <a href=\"" + EP + "#complaints-and-appeals\">Complaints and appeals</a>." },
    { id: "contact", roles: "author reviewer editor", q: "How do I contact the Editorial Office?",
      keys: "contact email office help human person talk support address",
      a: "Email " + mail + ", with the manuscript number or title in the subject line if it is about a manuscript. See <a href=\"/contact-us\">Contact us</a>." }
  ];
  var STARTERS = { author: ["howsubmit", "template", "fees", "time"], reviewer: ["rev-how", "rev-report", "rev-conf", "join"],
                   editor: ["ed-role", "review", "ed-own", "contact"] };

  // keyword matching, as the www.mycoasia.in help desk does (helpdesk.py)
  var STOP = ("a an the and or of to in on for with is are am be was were do does did i my me we our you your it this that can how what " +
    "when where which who why will would should could please kindly there their them have has had if as at by from about any get not no yes so " +
    "than then just also sir madam dear hi hello").split(" ");
  function stem(w) {
    var sufs = ["ings", "ing", "ies", "ied", "es", "ed", "s"];
    for (var i = 0; i < sufs.length; i++) {
      var s = sufs[i];
      if (w.length > s.length + 2 && w.slice(-s.length) === s) return w.slice(0, -s.length) + (s === "ies" || s === "ied" ? "y" : "");
    }
    return w;
  }
  function words(t) {
    var out = {};
    ((t || "").toLowerCase().match(/[a-z0-9]+/g) || []).forEach(function (w) {
      if (STOP.indexOf(w) < 0 && w.length > 1) out[stem(w)] = 1;
    });
    return out;
  }
  var DF = {};
  FAQ.forEach(function (e) {
    e._q = words(e.q); e._k = words(e.keys);
    Object.keys(Object.assign({}, e._q, e._k)).forEach(function (w) { DF[w] = (DF[w] || 0) + 1; });
  });
  function weight(w) { return Math.log((FAQ.length + 1) / (DF[w] || 1)) / Math.log(FAQ.length + 1); }
  function match(text, role) {
    var ws = Object.keys(words(text));
    if (!ws.length) return [];
    var known = ws.filter(function (w) { return DF[w]; }).length, out = [];
    FAQ.forEach(function (e) {
      var hq = 0, hk = 0;
      ws.forEach(function (w) { if (e._q[w]) hq += weight(w); else if (e._k[w]) hk += weight(w); });
      var score = (2 * hq + 1.5 * hk) / (known + 1.5);
      if (score && role && e.roles.split(" ").indexOf(role) >= 0) score *= 1.25;
      if (score) out.push([score, e]);
    });
    return out.sort(function (a, b) { return b[0] - a[0]; });
  }
  var MIN = 0.45;  // HELP_MIN_SCORE on www.mycoasia.in
  function byId(id) { return FAQ.filter(function (e) { return e.id === id; })[0]; }

  var role = "author", lastQ = "";
  var dock = document.createElement("div");
  dock.className = "help-dock";
  dock.innerHTML = '<button type="button" class="help-open" aria-controls="help-box" aria-expanded="false">' +
    '<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path fill="currentColor" d="M4 4h16a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H9l-5 4v-4a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2z"/></svg>' +
    '<span>Help &amp; contact</span></button>';
  var box = document.createElement("section");
  box.id = "help-box"; box.className = "help-box"; box.hidden = true; box.setAttribute("aria-label", "Help chat");
  box.innerHTML =
    '<div class="help-head"><b>Questions? Ask here</b><button type="button" class="help-x" aria-label="Close help">&times;</button></div>' +
    '<div class="help-roles" role="group" aria-label="I am"><span>I am:</span>' +
    '<button type="button" data-role="author" class="on">an author</button>' +
    '<button type="button" data-role="reviewer">a reviewer</button>' +
    '<button type="button" data-role="editor">an editor</button></div>' +
    '<div class="help-log" aria-live="polite"><div class="help-msg bot">Hello! I can answer common questions about ' +
    'submitting, reviewing and editing for MycoIndia. Type a question or choose one below.</div></div>' +
    '<div class="help-chips"></div>' +
    '<form class="help-form" autocomplete="off"><input type="text" name="q" maxlength="500" placeholder="Type your question…" ' +
    'aria-label="Your question" required><button>Ask</button></form>' +
    '<div class="help-foot">A person can help: <a href="mailto:' + EMAIL + '">' + EMAIL + '</a></div>';
  document.body.appendChild(dock);
  document.body.appendChild(box);
  var openBtn = dock.querySelector(".help-open"), log = box.querySelector(".help-log"),
      chips = box.querySelector(".help-chips"), form = box.querySelector(".help-form");

  function add(cls, text) {
    var d = document.createElement("div");
    d.className = "help-msg " + cls;
    d.textContent = text;
    log.appendChild(d); log.scrollTop = log.scrollHeight;
    return d;
  }
  function setChips(list) {
    chips.textContent = "";
    list.forEach(function (e) {
      var b = document.createElement("button");
      b.type = "button"; b.textContent = e.q;
      b.onclick = function () { ask(e.q, e.id); };
      chips.appendChild(b);
    });
  }
  function ask(text, fid) {
    lastQ = text;
    add("me", text);
    var entry = fid && byId(fid), ranked = entry ? [] : match(text, role), d = add("bot", "");
    if (!entry && ranked.length && ranked[0][0] >= MIN) entry = ranked[0][1];
    if (entry) {
      // the answer is the journal's own help text above, not anything typed by a visitor
      d.innerHTML = (fid ? "" : '<p class="help-q"></p>') + entry.a;
      if (!fid) d.querySelector(".help-q").textContent = entry.q;
      setChips(ranked.slice(1, 4).filter(function (r) { return r[0] >= MIN * 0.6 && r[1] !== entry; }).map(function (r) { return r[1]; }));
    } else {
      d.textContent = "Sorry, I don't have an answer for that yet. " + (ranked.length ? "Is it one of these? Otherwise, " : "");
      var a = document.createElement("a");
      a.href = "mailto:" + EMAIL + "?subject=MycoIndia%20question&body=" + encodeURIComponent(lastQ);
      a.textContent = "send your question to the Editorial Office";
      d.appendChild(a);
      d.appendChild(document.createTextNode("."));
      setChips(ranked.slice(0, 3).map(function (r) { return r[1]; }));
    }
    log.scrollTop = log.scrollHeight;
  }
  function starters() { setChips(STARTERS[role].map(byId)); }
  function open(on) {
    box.hidden = !on;
    openBtn.setAttribute("aria-expanded", on);
    if (on) { form.elements.q.focus(); if (!chips.children.length) starters(); }
  }
  openBtn.onclick = function () { open(box.hidden); };
  box.querySelector(".help-x").onclick = function () { open(false); openBtn.focus(); };
  document.addEventListener("keydown", function (e) { if (e.key === "Escape" && !box.hidden) open(false); });
  box.querySelectorAll(".help-roles button").forEach(function (b) {
    b.onclick = function () {
      role = b.getAttribute("data-role");
      box.querySelectorAll(".help-roles button").forEach(function (o) { o.classList.toggle("on", o === b); });
      starters();
    };
  });
  form.onsubmit = function (e) {
    e.preventDefault();
    var t = form.elements.q.value.trim();
    if (!t) return;
    form.elements.q.value = "";
    ask(t);
  };
})();
