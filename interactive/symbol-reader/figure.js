/* F4, chapter 2: a formula is cut into symbols from the left, by one rule. A capital letter begins a symbol, a small letter goes on
   with it, and a number counts it. The still twin is figs/F4/f4-02-symbol-reader.py. */
chbFigure("symbol-reader", (function () {
  var W = 400, H = 150, MARK = "#0F6868", COUNT = "#B45309";
  var F = ["NaHCO3", "CoCO3", "SnO2", "C9H8O4", "MgSO4", "SiO2"];
  var NAME = { Na: ["sodium", "sodium"], H: ["hydrogen", "hydrogen"], C: ["carbon", "carbon"], O: ["oxygen", "oxygen"], Co: ["cobalt", "cobalt"], Sn: ["tin", "thiếc"], Mg: ["magnesium", "magnesium"], S: ["sulfur", "sulfur"], Si: ["silicon", "silicon"] };

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 76%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, a) { return '<text class="' + c + '" x="' + x + '" y="' + y + '" text-anchor="' + (a || "middle") + '">' + s + "</text>"; }
  function cut(s) {
    var out = [];
    for (var i = 0; i < s.length; i++) {
      var ch = s.charAt(i);
      if (ch >= "A" && ch <= "Z") out.push({ s: ch, n: "", from: i, to: i + 1 });
      else {
        var last = out[out.length - 1];
        if (ch >= "0" && ch <= "9") last.n += ch; else last.s += ch;
        last.to = i + 1;
      }
    }
    return out;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var parts = cut(F[v.f - 1]), k = Math.min(v.n, parts.length), atoms = 0;
      for (var i = 0; i < k; i++) atoms += Number(parts[i].n || 1);
      return { elements: k, atoms: atoms, say: k === 0 ? "start" : k === parts.length ? "done" : "going" };
    },
    draw: function (v, m, t) {
      var s = F[v.f - 1], parts = cut(s), vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      var x0 = 200 - 9 * s.length, read = m.elements ? parts[m.elements - 1].to : 0;
      for (var i = 0; i < s.length; i++) out += text(i < read ? "lab" : "num", x0 + 18 * i + 9, 36, s.charAt(i));
      if (read) out += '<rect x="' + x0 + '" y="46" width="' + 18 * read + '" height="3" fill="' + MARK + '"/>';
      for (var k = 0; k < m.elements; k++) {
        var x = 10 + 97 * k;
        out += '<rect x="' + x + '" y="72" width="50" height="34" rx="4" fill="' + MARK + '" fill-opacity="0.16" stroke-width="1.4" ' + ink("stroke", MARK) + "/>" +
          text("lab", x + 25, 94, parts[k].s) + text("num", x + 25, 126, NAME[parts[k].s][vi ? 1 : 0]);
        if (parts[k].n) out += '<text class="lab" x="' + (x + 56) + '" y="94" ' + ink("fill", COUNT) + ">× " + parts[k].n + "</text>";
      }
      return out;
    },
  };
})());
