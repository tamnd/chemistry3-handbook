/* E2, chapter 10: the wall of a lead pipe in four steps. The numbers are the same as in figs/E2/e2-10-pipes.py. They are a drawing of the idea and no
   measurement. */
chbFigure("skin-goes", (function () {
  var W = 420, H = 260, X0 = 20, X1 = 400, METAL = 206, TOP = 30, THICK = 78;
  var RED = "#BE123C", BROWN = "#B45309", SKIN = "#E7C79A", LINE = "#92400E";
  // thickness of the skin at 13 places, number of phosphates, number of lead dots
  var STEPS = [
    { skin: [0.50, 0.54, 0.48, 0.52, 0.55, 0.50, 0.47, 0.53, 0.51, 0.49, 0.54, 0.50, 0.52], salts: 7, lead: 1, say: "whole" },
    { skin: [0.30, 0.34, 0.24, 0.30, 0.36, 0.28, 0.20, 0.26, 0.32, 0.25, 0.33, 0.30, 0.27], salts: 0, lead: 5, say: "thin" },
    { skin: [0.16, 0.20, 0, 0, 0.15, 0.18, 0.05, 0, 0, 0.10, 0.17, 0, 0.06], salts: 0, lead: 13, say: "gaps" },
    { skin: [0.24, 0.27, 0.10, 0.10, 0.22, 0.25, 0.14, 0.09, 0.10, 0.18, 0.24, 0.10, 0.15], salts: 8, lead: 4, say: "again" }];
  var LEADS = [[0.22, 0.42], [0.71, 0.30], [0.46, 0.66], [0.88, 0.62], [0.10, 0.75], [0.33, 0.15], [0.60, 0.12], [0.79, 0.86], [0.30, 0.90], [0.93, 0.16], [0.08, 0.22], [0.55, 0.40], [0.62, 0.92]];
  var SALTS = [[0.12, 0.55], [0.36, 0.72], [0.60, 0.80], [0.84, 0.44], [0.50, 0.22], [0.92, 0.86], [0.18, 0.90], [0.70, 0.60]];
  var FLAKES = [[0.24, 0.18, 20], [0.63, 0.1, -25], [0.44, 0.45, 50]];
  var LOW = METAL - 0.6 * THICK - 12;

  function spot(p) { return [X0 + p[0] * (X1 - X0), LOW - p[1] * (LOW - TOP - 12)]; }
  function triangle(x, y, r) {
    return [90, 210, 330].map(function (a) {
      a = a * Math.PI / 180;
      return (x + r * Math.cos(a)).toFixed(1) + "," + (y - r * Math.sin(a)).toFixed(1);
    }).join(" ");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = STEPS[v.step - 1];
      return { lead: s.lead, salts: s.salts, open: s.skin.filter(function (d) { return d === 0; }).length, say: s.say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", s = STEPS[v.step - 1], out = [], top;
      function word(x, y, text, end) { return '<text class="lab" x="' + x + '" y="' + y + '"' + (end ? ' text-anchor="' + end + '"' : "") + ">" + text + "</text>"; }
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push('<rect x="' + X0 + '" y="' + TOP + '" width="' + (X1 - X0) + '" height="' + (METAL - TOP) + '" fill="#DCEBF5"/>');
      out.push('<rect x="' + X0 + '" y="' + METAL + '" width="' + (X1 - X0) + '" height="30" fill="#9CA3AF"/>');
      top = s.skin.map(function (d, i) { return t.f2(X0 + i * (X1 - X0) / 12) + "," + t.f2(METAL - THICK * d); });
      out.push('<polygon points="' + X0 + "," + METAL + " " + top.join(" ") + " " + X1 + "," + METAL + '" fill="' + SKIN + '"/>');
      out.push('<polyline points="' + top.join(" ") + '" style="fill:none;stroke:' + LINE + ';stroke-width:1.4"/>');
      SALTS.slice(0, s.salts).forEach(function (p) { p = spot(p); out.push('<polygon points="' + triangle(p[0], p[1], 6) + '" fill="' + BROWN + '"/>'); });
      LEADS.slice(0, s.lead).forEach(function (p) { p = spot(p); out.push('<circle cx="' + t.f2(p[0]) + '" cy="' + t.f2(p[1]) + '" r="4" fill="' + RED + '"/>'); });
      if (v.step === 3) FLAKES.forEach(function (f) {
        var x = X0 + f[0] * (X1 - X0), y = METAL - 14 - f[1] * 100;
        out.push('<polygon transform="rotate(' + -f[2] + " " + t.f2(x) + " " + t.f2(y) + ')" points="' + t.f2(x - 9) + "," + t.f2(y) + " " + t.f2(x) + "," + t.f2(y - 4) + " " + t.f2(x + 9) + "," + t.f2(y) + " " + t.f2(x) + "," + t.f2(y + 4) +
          '" style="fill:' + SKIN + ";stroke:" + LINE + ';stroke-width:1"/>');
      });
      out.push(word(X0 + 4, 20, vi ? "nước" : "water"));
      out.push('<text x="210" y="225" text-anchor="middle" font-size="12" fill="#1a1a1a">' + (vi ? "kim loại chì" : "lead metal") + "</text>");
      out.push('<circle cx="26" cy="248" r="4" fill="' + RED + '"/>' + word(35, 252, vi ? "chì trong nước" : "lead in the water"));
      out.push('<polygon points="' + triangle(166, 249, 6) + '" fill="' + BROWN + '"/>' + word(176, 252, "phosphate"));
      out.push('<rect x="284" y="243" width="16" height="9" style="fill:' + SKIN + ";stroke:" + LINE + '"/>' + word(306, 252, vi ? "lớp muối chì" : "the skin"));
      return out.join("");
    },
  };
})());
