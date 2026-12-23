/* A1, chapter 1: one link of the chain breaks; see figure.yaml. The colours are those of the volume (figs/A1/_a1.py), mixed with the
   ink of the page so that they are light on a dark page. */
chbFigure("break-one-link", (function () {
  var W = 400, H = 230, RIGHT = "#0F6868", WRONG = "#BE123C", TRUTH = 20, X0 = 34, X1 = 392, Y0 = 212, Y1 = 78, TOP = 32;
  var CASES = [["none", TRUTH, 1.5], ["sample", 12, 1.5], ["prepare", TRUTH * 2 / 3, 1.5], ["measure", 22, 6], ["compare", TRUTH / 0.8, 1.5]];
  var VERBS = { en: ["ask", "sample", "prepare", "separate", "measure", "compare", "tell"],
                vi: ["hỏi", "lấy mẫu", "chuẩn bị", "tách", "đo", "so sánh", "trả lời"] };
  var PLACE = [-1, 1, 2, 4, 5];           // the box of the broken link in the chain

  function Y(v) { return Y0 - (Y0 - Y1) * v / TOP; }
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var k = CASES[Math.round(v.link)];
      return { value: k[1], bar: k[2], away: k[1] - TRUTH, say: k[0] };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], names = VERBS[t.lang === "vi" ? "vi" : "en"];
      var bad = PLACE[Math.round(v.link)], step = 56.4, x = 210, colour = m.say === "none" || m.say === "measure" ? RIGHT : WRONG;
      names.forEach(function (name, k) {
        var a = 4 + k * step, broken = k === bad;
        if (k) out.push('<line class="axis" x1="' + t.f2(a - 6) + '" y1="28" x2="' + t.f2(a) + '" y2="28"/>');
        out.push('<rect x="' + t.f2(a) + '" y="15" width="50" height="26" rx="4" fill="none" stroke-width="' + (broken ? 2.2 : 0.9) + '"' +
          (broken ? ' stroke-dasharray="5 3"' : "") + ' style="' + ink("stroke", broken ? WRONG : "#6B7280") + '"/>');
        out.push('<text class="num" x="' + t.f2(a + 25) + '" y="32" text-anchor="middle">' + name + "</text>");
        if (broken) out.push('<line x1="' + t.f2(a + 25) + '" y1="44" x2="' + t.f2(a + 25) + '" y2="58" stroke-width="2" style="' + ink("stroke", WRONG) + '"/>');
      });
      [0, 10, 20, 30].forEach(function (k) {
        out.push('<line class="tick" x1="' + (X0 - 4) + '" y1="' + t.f2(Y(k)) + '" x2="' + X0 + '" y2="' + t.f2(Y(k)) + '"/>');
        out.push('<text class="num" x="' + (X0 - 7) + '" y="' + t.f2(Y(k) + 4) + '" text-anchor="end">' + t.num(k, 0) + "</text>");
      });
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X0 + '" y2="' + (Y1 - 6) + '"/><line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X1 + '" y2="' + Y0 + '"/>');
      out.push('<line class="axis" x1="' + X0 + '" y1="' + t.f2(Y(TRUTH)) + '" x2="' + X1 + '" y2="' + t.f2(Y(TRUTH)) + '" stroke-dasharray="5 4"/>');
      out.push('<text class="lab" x="' + (X0 + 8) + '" y="' + t.f2(Y(TRUTH) - 5) + '">' + (t.lang === "vi" ? "giá trị thật" : "truth") + "</text>");
      out.push('<g stroke-width="2.4" style="' + ink("stroke", colour) + '">');
      [[x, m.value - m.bar, x, m.value + m.bar], [x - 9, m.value - m.bar, x + 9, m.value - m.bar], [x - 9, m.value + m.bar, x + 9, m.value + m.bar]].forEach(function (s) {
        out.push('<line x1="' + s[0] + '" y1="' + t.f2(Y(s[1])) + '" x2="' + s[2] + '" y2="' + t.f2(Y(s[3])) + '"/>');
      });
      out.push('</g><circle cx="' + x + '" cy="' + t.f2(Y(m.value)) + '" r="5" stroke="none" style="' + ink("fill", colour) + '"/>');
      out.push('<text class="lab" x="' + (x + 18) + '" y="' + t.f2(Y(m.value) - 8) + '" style="' + ink("fill", colour) + '">' + t.num(m.value, 0) + " ± " + t.num(m.bar, 1) + "</text>");
      return out.join("");
    },
  };
})());
