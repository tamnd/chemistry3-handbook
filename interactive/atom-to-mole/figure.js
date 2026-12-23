/* S15, chapter 2: a cube of gold with 1, 10, 100 ... atoms, and at last one mole; see figure.yaml. Each step has ten times as many atoms, and the
   edge grows by the cube root of ten, 2.15. */
chbFigure("atom-to-mole", (function () {
  var W = 440, H = 262, NA = 6.02214076e23, MOLAR = 196.97, DENSITY = 19.3, UP = "⁰¹²³⁴⁵⁶⁷⁸⁹", MARK = "#0F6868";
  function mix(hex, part) { return "color-mix(in srgb, " + hex + " " + part + "%, var(--ink, #1a1a1a))"; }
  function atoms(n) { return n === 24 ? NA : Math.pow(10, n); }
  function edge(n) { return Math.cbrt(atoms(n) * MOLAR / NA / DENSITY) * 1e4; }          /* micrometres */
  function power(e) { return "10" + String(e).split("").map(function (d) { return UP[+d]; }).join(""); }
  function named(um, t) {
    var u = um < 1 ? ["nm", 1e3] : um < 1000 ? ["µm", 1] : um < 10000 ? ["mm", 1e-3] : ["cm", 1e-4], x = um * u[1];
    return t.num(x < 10 ? x : Math.round(x), x < 10 ? (x < 1 ? 2 : 1) : 0) + " " + u[0];
  }
  function cube(x, y, s, fill, side, top) {
    var d = 0.32 * s, line = ' stroke="#1a1a1a" stroke-width="1.1" stroke-linejoin="round"';
    return '<rect x="' + x.toFixed(2) + '" y="' + (y - s).toFixed(2) + '" width="' + s.toFixed(2) + '" height="' + s.toFixed(2) + '" fill="' + fill + '"' + line + "/>" +
      '<path d="M' + x.toFixed(2) + " " + (y - s).toFixed(2) + "l" + d.toFixed(2) + " " + (-d).toFixed(2) + "h" + s.toFixed(2) + "l" + (-d).toFixed(2) + " " + d.toFixed(2) + 'z" fill="' + top + '"' + line + "/>" +
      '<path d="M' + (x + s).toFixed(2) + " " + (y - s).toFixed(2) + "l" + d.toFixed(2) + " " + (-d).toFixed(2) + "v" + s.toFixed(2) + "l" + (-d).toFixed(2) + " " + d.toFixed(2) + 'z" fill="' + side + '"' + line + "/>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = v.n;
      return { edge: edge(n), say: n === 0 ? "atom" : n < 10 ? "none" : n < 16 ? "lens" : n < 18 ? "speck" : n < 24 ? "grain" : "mole" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", n = v.n, out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k, x;
      function word(x, y, words, cls, more) { out += '<text class="' + (cls || "lab") + '" x="' + t.f2(x) + '" y="' + y + '"' + (more || "") + ">" + words + "</text>"; }
      function at(um) { return 30 + (Math.log10(um) + 4) * 41; }                       /* from 0.1 nm to 10 cm */
      var teal = ' style="fill:' + mix(MARK, 78) + '"';

      if (n === 0) out += '<circle cx="85" cy="90" r="42" fill="#E3C170" stroke="#1a1a1a" stroke-width="1.2"/>';
      else {
        out += cube(36, 142, 92, "#E8D3A0", "#D2B36C", "#F2E6C6");
        out += cube(36, 142, 92 * edge(n - 1) / m.edge, "#E3C170", "#C09A48", "#EFDCA8");
      }
      word(190, 44, n === 0 ? (vi ? "1 nguyên tử vàng" : "1 atom of gold") : (n === 24 ? "6" + (vi ? "," : ".") + "02 × 10²³" : power(n)) + (vi ? " nguyên tử vàng" : " atoms of gold"), "lab", ' font-size="17"');
      word(190, 76, (vi ? "cạnh: " : "edge: ") + named(m.edge, t), "lab", teal);
      if (n > 0) {
        word(190, 104, vi ? "khối nhỏ ở góc:" : "the small cube in the corner:");
        word(190, 124, vi ? "bước ngay trước" : "the step before");
      }

      /* the line of sizes, with the bands of the microscope and of the eye */
      out += '<rect x="' + t.f2(at(0.3)) + '" y="164" width="' + t.f2(at(1e5) - at(0.3)) + '" height="15" fill="#1D4ED8" fill-opacity="0.16"/>';
      out += '<rect x="' + t.f2(at(50)) + '" y="182" width="' + t.f2(at(1e5) - at(50)) + '" height="15" fill="#B45309" fill-opacity="0.2"/>';
      word(at(0.3) + 4, 176, vi ? "kính hiển vi quang học" : "a light microscope", "num");
      word(at(50) + 4, 194, vi ? "mắt bạn" : "your eye", "num");
      out += '<line class="line" x1="22" y1="212" x2="418" y2="212"/>';
      [["0.1 nm", 1e-4], ["", 1e-3], ["", 1e-2], ["", 0.1], ["1 µm", 1], ["", 10], ["", 100], ["1 mm", 1000], ["1 cm", 1e4], ["", 1e5]].forEach(function (q) {
        x = at(q[1]);
        out += '<line class="tick" x1="' + t.f2(x) + '" y1="207" x2="' + t.f2(x) + '" y2="217"/>';
        if (q[0]) word(x, 233, vi ? q[0].replace(".", ",") : q[0], "num", ' text-anchor="middle"');
      });
      x = at(m.edge);
      out += '<line x1="' + t.f2(x) + '" y1="199" x2="' + t.f2(x) + '" y2="212" style="stroke:' + mix(MARK, 78) + '" stroke-width="1.6"/>';
      out += '<circle cx="' + t.f2(x) + '" cy="212" r="6" fill="' + MARK + '" stroke="#fff" stroke-width="1.2"/>';
      word(220, 254, vi ? "cạnh thật của khối" : "the real edge of the cube", "lab", ' text-anchor="middle"');
      return out;
    },
  };
})());
