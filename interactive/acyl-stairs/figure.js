/* O2, chapter 5: two steps of the ladder of acyl compounds and the middle between them. Classes and a direction only, with R for any chain: the figure names
   no reagent and no substance. The still twin is figs/O2/o2-05-acyl-stairs.py. */
chbFigure("acyl-stairs", (function () {
  var W = 480, H = 250, OUT = "#B45309", IN = "#1D4ED8", MID = "#0F766E", RED = "#B91C1C";
  // group, pKa of its acid (rounded), names. The last one comes in as OH and gives its proton away afterwards
  var STEPS = [["Cl", -7, "acid chloride", "acid chloride"], ["OCOR", 5, "anhydride", "anhydride"], ["SR", 10.6, "thioester", "thioester"],
    ["OR", 16, "ester", "ester"], ["NH₂", 35, "amide", "amide"], ["OH", 14, "carboxylate", "carboxylate"]];
  function f1(q) { return q.toFixed(1); }
  function ink(kind, hex) { return 'style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(x, y, s, hex, at) {
    return '<text class="lab" x="' + f1(x) + '" y="' + f1(y) + '" text-anchor="' + (at || "middle") + '"' + (hex ? " " + ink("fill", hex) : "") + ">" + s + "</text>";
  }
  function line(x1, y1, x2, y2) {
    return '<line class="axis" stroke-width="1.6" x1="' + f1(x1) + '" y1="' + f1(y1) + '" x2="' + f1(x2) + '" y2="' + f1(y2) + '"/>';
  }
  function arrow(x, y, hex) {
    return '<path fill="none" stroke-width="2" d="M' + x + " " + y + "h34m-8 -5l8 5l-8 5" + '" ' + ink("stroke", hex) + "/>";
  }
  function flat(x, y, group, hex) {
    return line(x - 27, y + 16, x - 1, y) + line(x - 2.5, y - 1, x - 2.5, y - 26) + line(x + 2.5, y - 1, x + 2.5, y - 26) + line(x + 1, y, x + 23, y + 13) +
      text(x, y - 31, "O", RED) + text(x - 35, y + 25, "R") + text(x + 25, y + 25, group, hex, "start");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = STEPS[v.from - 1], b = STEPS[v.to - 1];
      return { old: a[1], next: b[1], say: v.from === v.to ? "same" : v.from > v.to ? "up" : a[1] > b[1] ? "caught" : "down" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", a = STEPS[v.from - 1], b = STEPS[v.to - 1], n = vi ? 3 : 2, digits = function (q) { return q === 10.6 ? 1 : 0; };
      var goes = m.say === "down" ? a : m.say === "same" ? null : b, back = m.say === "up", x = 214, y = 124, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      out.push(text(68, 24, vi ? "bắt đầu" : "the start"), text(68, 42, a[n]), text(x, 24, vi ? "ở giữa" : "the middle"), text(400, 24, vi ? "kết thúc" : "the end"), text(400, 42, b[n]));
      out.push(flat(62, y, a[0], OUT), arrow(116, y, IN), text(134, y - 12, b[0] + (vi ? " vào" : " in"), IN));
      out.push(line(x, y - 32, x, y + 32), line(x - 34, y, x + 34, y), text(x, y - 38, "O⁻", RED), text(x - 43, y + 5, "R"));
      out.push(text(x + 38, y + 5, a[0], OUT, "start"), text(x + 40, y - 14, t.num(a[1], digits(a[1])), OUT, "start"));
      out.push(text(x - 7, y + 48, b[0], IN, "start"), text(x - 22, y + 48, t.num(b[1], digits(b[1])), IN, "end"));
      if (goes === a) out.push('<ellipse fill="none" stroke-width="2.2" cx="' + (x + 38 + 4.5 * a[0].length) + '" cy="' + y + '" rx="' + (10 + 4.5 * a[0].length) + '" ry="12" ' + ink("stroke", MID) + "/>");
      if (goes === b) out.push('<ellipse fill="none" stroke-width="2.2" cx="' + (x - 7 + 4.5 * b[0].length) + '" cy="' + (y + 43) + '" rx="' + (10 + 4.5 * b[0].length) + '" ry="12" ' + ink("stroke", MID) + "/>");
      if (back) {
        out.push('<path stroke-width="3" fill="none" d="M318 ' + (y - 9) + "l22 18m0 -18l-22 18" + '" ' + ink("stroke", "#BE123C") + "/>");
      } else out.push(arrow(312, y, OUT), text(330, y - 12, a[0] + (vi ? " ra" : " out"), OUT));
      if (v.to === 6) out.push(line(395 - 27, y + 16, 394, y), line(392.5, y - 1, 392.5, y - 26), line(397.5, y - 1, 397.5, y - 26), line(396, y, 418, y + 13), text(395, y - 31, "O", RED), text(360, y + 25, "R"),
        text(420, y + 25, "O⁻", IN, "start"), text(410, y + 48, vi ? "H⁺ đã rời đi" : "H⁺ has gone", "#6B7280"));
      else out.push(flat(395, y, b[0], IN));
      out.push(text(W / 2, 212, { down: vi ? "xuống thang: vòng khoanh nhóm có số nhỏ hơn, nhóm cũ" : "down the ladder: the ring marks the lower number, the old group",
        up: vi ? "lên thang: nhóm mới có số nhỏ hơn và lại rời đi" : "up the ladder: the new group has the lower number and goes out again",
        same: vi ? "cùng một bậc: hai con số bằng nhau" : "the same step: the two numbers are equal",
        caught: vi ? "xuống thang, dù nhóm OH mới có số nhỏ hơn" : "down the ladder, although the new OH has the lower number" }[m.say], MID));
      out.push(text(W / 2, 236, vi ? "con số là pKa của acid ứng với nhóm" : "the number is the pKa of the acid of the group", "#6B7280"));
      return out.join("");
    },
  };
})());
