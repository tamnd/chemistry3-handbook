/* S13, chapter 10: the three questions for two atoms, side by side, with the sizes hidden first; see figure.yaml.
   The still picture is figs/S13/s13-10-tug-meter.py. */
chbFigure("tug-meter", (function () {
  var W = 400, H = 240, PLUS = "#BE123C", MINUS = "#1D4ED8", GREY = "#475569", CLOUD = "#8FA3B0";
  var NAME = "H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca".split(" ");
  var R = [31, 28, 128, 96, 84, 76, 71, 66, 57, 58, 166, 141, 121, 111, 107, 105, 102, 106, 203, 176];
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 74%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, a) { return '<text class="' + c + '" x="' + x + '" y="' + y + '" text-anchor="' + (a || "middle") + '">' + s + "</text>"; }
  function atom(z) {
    var n = z <= 2 ? 1 : z <= 10 ? 2 : z <= 18 ? 3 : 4, inner = [0, 2, 10, 18][n - 1];
    return { z: z, name: NAME[z - 1], r: R[z - 1], shells: n, inner: inner, through: z - inner };
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = atom(v.a), b = atom(v.b), who = a.r > b.r ? a : b, other = who === a ? b : a, say;
      if (v.a === v.b) say = "same";
      else if (!v.look) say = "hidden";
      else if (a.shells === b.shells) say = who.z < other.z ? "plus" : "few";
      else if (a.through === b.through) say = "shell";
      else say = (a.shells > b.shells) === (a.through > b.through) ? "open" : "both";
      return { a: a, b: b, ta: a.through, tb: b.through, who: who.name, say: say };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", two = [m.a, m.b], i, j, y, w, r, x;
      var rows = [[vi ? "1. điện tích dương" : "1. plus", "z", PLUS, 20], [vi ? "2. số lớp" : "2. shells", "shells", GREY, 4],
        [vi ? "3. electron ở giữa" : "3. between", "inner", MINUS, 20], [vi ? "lọt qua, tới +" : "through, up to +", "through", PLUS, 20]];
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      for (i = 0; i < 4; i++) {
        y = 34 + 56 * i;
        out.push(text("lab", 6, y - 14, rows[i][0], "start"));
        for (j = 0; j < 2; j++) {
          w = 130 * two[j][rows[i][1]] / rows[i][3];
          out.push(text("num", 20, y + 6 + 17 * j, two[j].name));
          out.push('<rect x="36" y="' + (y - 6 + 17 * j) + '" width="' + t.f2(w) + '" height="13" fill-opacity="0.65" ' + ink("fill", rows[i][2]) + "/>");
          out.push(text("num", t.f2(42 + w), y + 5 + 17 * j, String(two[j][rows[i][1]]), "start"));
        }
      }
      for (j = 0; j < 2; j++) {
        x = 300; y = 62 + 118 * j; r = 0.25 * two[j].r;
        if (v.look) {
          out.push('<circle cx="' + x + '" cy="' + y + '" r="' + t.f2(r) + '" fill-opacity="0.5" ' + ink("fill", CLOUD) + "/>");
          out.push(text("num", x + 54, y + 5, two[j].r + " pm", "start"));
        } else {
          out.push('<circle cx="' + x + '" cy="' + y + '" r="24" fill="none" stroke-dasharray="4 4" stroke-width="1.5" ' + ink("stroke", CLOUD) + "/>");
          out.push(text("num", x + 54, y + 5, "?", "start"));
        }
        out.push(text("lab", x, y + 5, two[j].name));
      }
      return out.join("");
    },
  };
})());
