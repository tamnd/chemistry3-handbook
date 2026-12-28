/* F6, chapter 6: four bodies, four steps of the weight, one curve. See figure.yaml. */
chbFigure("atw-heat-against-weight", (function () {
  var W = 460, H = 262, BLUE = "#1D4ED8", GREY = "#6B7280", GREEN = "#0F6B5F", ORANGE = "#B45309";
  var BODY = [["copper", "đồng", 0.0949, 806.48], ["lead", "chì", 0.0293, 2597.4], ["silver", "bạc", 0.0557, 2688.17], ["sulfur", "lưu huỳnh", 0.188, 201]];
  var PART = [0.25, 0.5, 0.75, 1], NAME = ["1/4", "1/2", "3/4", "1"];

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }

  function X(a) { return 48 + 0.88 * a; }
  function Y(h) { return 222 - 960 * h; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var b = BODY[v.metal], weight = 0.16 * b[3] * PART[v.step], product = weight * b[2];
      return { weight: weight, product: product, say: Math.abs(product / 6 - 1) < 0.03 ? "fits" : product < 6 ? "low" : "high" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi";
      function words(p, q, text, more) { out.push('<text class="lab" x="' + t.f2(p) + '" y="' + t.f2(q) + '" ' + (more || "") + ">" + text + "</text>"); }
      function line(p, q, r, s, more) { out.push('<line x1="' + t.f2(p) + '" y1="' + t.f2(q) + '" x2="' + t.f2(r) + '" y2="' + t.f2(s) + '" ' + (more || "") + "/>"); }
      var b = BODY[v.metal], way = [], a;
      [0, 0.05, 0.1, 0.15, 0.2].forEach(function (h) {
        line(X(0), Y(h), X(450), Y(h), 'stroke="' + GREY + '" stroke-width="0.4"');
        words(X(0) - 6, Y(h) + 4, t.num(h, h ? 2 : 0), 'text-anchor="end" ' + ink("fill", GREY));
      });
      [0, 100, 200, 300, 400].forEach(function (n) { words(X(n), 238, t.num(n, 0), 'text-anchor="middle" ' + ink("fill", GREY)); });
      line(X(0), Y(0.205), X(0), Y(0), ink("stroke", GREY) + ' stroke-width="1.3"');
      line(X(0), Y(0), X(450), Y(0), ink("stroke", GREY) + ' stroke-width="1.3"');
      for (a = 30; a <= 450; a += 3) way.push((way.length ? "L" : "M") + t.f2(X(a)) + " " + t.f2(Y(6 / a)));
      out.push('<path d="' + way.join("") + '" fill="none" stroke-width="2.2" ' + ink("stroke", GREEN) + "/>");
      words(X(450), 12, vi ? "trên đường cong, tích bằng 6,0" : "on the curve the product is 6.0", 'text-anchor="end" ' + ink("fill", GREEN));
      words(X(0) - 40, 12, vi ? "nhiệt dung riêng, nước = 1" : "specific heat, water = 1", ink("fill", GREY));
      words(X(225), 256, vi ? "trọng lượng của nguyên tử, oxygen = 16" : "weight of the atom, oxygen = 16", 'text-anchor="middle" ' + ink("fill", GREY));
      line(X(0), Y(b[2]), X(450), Y(b[2]), ink("stroke", BLUE) + ' stroke-width="1" stroke-dasharray="6 4"');
      words(X(450), Y(b[2]) + (v.metal === 1 ? -26 : 17), b[vi ? 1 : 0] + ", " + t.num(b[2], 4), 'text-anchor="end" font-weight="bold" ' + ink("fill", BLUE));
      PART.forEach(function (p, k) {
        var x = X(0.16 * b[3] * p), on = k === v.step, hex = on ? (m.say === "fits" ? BLUE : ORANGE) : GREY;
        out.push('<circle cx="' + t.f2(x) + '" cy="' + t.f2(Y(b[2])) + '" r="' + (on ? 6.5 : 3.5) + '" stroke-width="1.3" ' + (on ? 'fill="' + hex + '"' : 'fill="none"') + ' stroke="' + hex + '"/>');
        if (on) words(Math.max(x, X(0) + 14), Y(b[2]) - 11, NAME[k], 'text-anchor="middle" font-weight="bold" ' + ink("fill", hex));
      });
      return out.join("");
    },
  };
})());
