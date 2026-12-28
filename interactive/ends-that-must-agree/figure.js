/* P9, chapter 11: the right end of a chain turns until equal signs meet; see figure.yaml. */
chbFigure("ends-that-must-agree", (function () {
  var W = 460, H = 270, PI = Math.PI, GREY = "#6B7280", GREEN = "#15803D", PLUS = "#1D4ED8", MINUS = "#B45309", RED = "#B91C1C", BLACK = "#1F2328";
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(x, y, s, anchor, extra) { return '<text class="num" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>"; }
  function line(a, b, width, hex, extra) {
    return '<line x1="' + a[0].toFixed(2) + '" y1="' + a[1].toFixed(2) + '" x2="' + b[0].toFixed(2) + '" y2="' + b[1].toFixed(2) + '" stroke-width="' + width + '" ' + ink("stroke", hex) + (extra || "") + "/>";
  }
  function disc(p, r, black) {
    return '<circle cx="' + p[0].toFixed(2) + '" cy="' + p[1].toFixed(2) + '" r="' + r + '" stroke-width="1.5" stroke="' + BLACK + '" fill="' + (black ? BLACK : "#FFFFFF") + '" style="stroke:var(--ink, #1F2328);fill:' + (black ? "var(--ink, #1F2328)" : "var(--paper, #FFFFFF)") + '"/>';
  }
  function put(x, y, u, w, turn) {        /* the point (u, w), w upwards, after a turn like the hands of a clock */
    var a = turn * PI / 180;
    return [x + u * Math.cos(a) + w * Math.sin(a), y - (w * Math.cos(a) - u * Math.sin(a))];
  }
  function lobe(x, y, turn, long, hex) {
    var d = "", k, s, p;
    for (k = 0; k < 40; k += 1) {
      s = 2 * PI * k / 40;
      p = put(x, y, 0.45 * long * Math.sin(s) * Math.sqrt((1 - Math.cos(s)) / 2), long * (1 - Math.cos(s)) / 2, turn);
      d += (k ? "L" : "M") + p[0].toFixed(2) + " " + p[1].toFixed(2);
    }
    return '<path d="' + d + 'Z" fill-opacity="0.45" stroke-width="1.2" fill="' + hex + '" ' + ink("stroke", hex) + "/>";
  }
  function end(x, y, left, turn, up, down, long, inside) {  /* one end from the front; the black mark is the outer group, or the inner one if `inside` */
    var s = left ? -1 : 1, arm = long * 1.02, a = put(x, y, s * arm, 0, turn), b = put(x, y, -s * arm, 0, turn);
    return line(a, b, 2, BLACK) + lobe(x, y, turn, long, up) + lobe(x, y, turn + 180, long, down) + disc(a, 6, !inside) + disc(b, 6, !!inside) + disc([x, y], 2.5, true);
  }
  function curl(x, y, r, clock, hex) {    /* an arrow round (x, y) over the top */
    var d = "", k, a, p, q, n = 24;
    for (k = 0; k <= n; k += 1) {
      a = (clock ? -50 + 100 * k / n : 50 - 100 * k / n) * PI / 180;
      p = [x + r * Math.sin(a), y - r * Math.cos(a)];
      d += (k ? "L" : "M") + p[0].toFixed(2) + " " + p[1].toFixed(2);
    }
    a = (clock ? 50 : -50) * PI / 180;
    q = clock ? 1 : -1;
    d += "M" + (p[0] - q * 9 * Math.cos(a - q * 0.45)).toFixed(2) + " " + (p[1] - q * 9 * Math.sin(a - q * 0.45)).toFixed(2) + "L" + p[0].toFixed(2) + " " + p[1].toFixed(2);
    d += "L" + (p[0] - q * 9 * Math.cos(a + q * 0.55)).toFixed(2) + " " + (p[1] - q * 9 * Math.sin(a + q * 0.55)).toFixed(2);
    return '<path fill="none" stroke-width="2" d="' + d + '" ' + ink("stroke", hex) + "/>";
  }
  function number(atoms, j, r) { return Math.sqrt(2 / (atoms + 1)) * Math.sin(j * r * PI / (atoms + 1)); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var j = v.atoms / 2 + v.light, a = number(v.atoms, j, 1), b = number(v.atoms, j, v.atoms), s = v.turn === 0 ? 0 : Math.sin(v.turn * PI / 180), p = s === 0 ? 0 : -a * b * s, q = p / Math.abs(a * b);
      return { orbital: j, product: p, say: q > 0.9 ? "bond" : q > 0.001 ? "partly" : q > -0.001 ? "nothing" : "apart" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", y = 160, out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', r, x, c, up;
      var good = m.product > 0.001, none = Math.abs(m.product) <= 0.001, hex = none ? GREY : good ? GREEN : RED;
      up = number(v.atoms, m.orbital, v.atoms) > 0;
      out += text(20, 26, (vi ? "orbital " : "orbital ") + m.orbital + (vi ? ", nhìn từ bên cạnh:" : ", from the side:"), "start");
      for (r = 1; r <= v.atoms; r += 1) {      /* the whole orbital, small, with its upper and lower lobes */
        x = 210 + 38 * (r - 1);
        c = number(v.atoms, m.orbital, r);
        if (r > 1) out += line([x - 38, 40], [x, 40], 1.2, GREY);
        out += lobe(x, 40, 0, 50 * Math.abs(c), c > 0 ? PLUS : MINUS) + lobe(x, 40, 180, 50 * Math.abs(c), c > 0 ? MINUS : PLUS);
      }
      out += end(172, y, true, 90, PLUS, MINUS, 50, false) + end(288, y, false, v.turn, up ? PLUS : MINUS, up ? MINUS : PLUS, 50, false);
      if (v.turn !== 0) out += curl(288, y, 72, v.turn > 0, GREY);
      out += text(100, y + 4, vi ? "đầu trái" : "left end", "end") + text(366, y + 4, vi ? "đầu phải" : "right end", "start");
      out += line([222, y + 66], [238, y + 66], 3, hex, none ? ' stroke-dasharray="3 3"' : "");
      out += text(230, y + 90, none ? (vi ? "chưa gặp" : "no meeting yet") : good ? (vi ? "dấu giống nhau" : "equal signs") : (vi ? "dấu ngược nhau" : "opposite signs"));
      return out;
    },
  };
})());
