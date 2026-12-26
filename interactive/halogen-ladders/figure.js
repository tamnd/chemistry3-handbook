/* I1, chapter 11: two ladders from sodium and a halogen to the salt, one step at a time; see figure.yaml. The elements stand at zero. Energy
   goes in upward and comes out downward, as in figs/I1/i1-11-why-fluorine-wins.py. */
chbFigure("halogen-ladders", (function () {

  var W = 460, H = 320, ZERO = 150, K = 0.158, METAL = 609.4;
  var NAME = ["F", "Cl", "Br", "I"], HUE = ["#4D7C0F", "#0F6868", "#B3471B", "#6D28D9"];
  var HALF = [78.99, 121.679, 111.884, 106.838], TAKE = [-334.4, -354.8, -331.0, -303.8], LAST = [-927.6, -787.4, -751.4, -700.1];
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>";
  }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line' + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function stroke(x1, y1, x2, y2, hex, w, extra) { return line("", x1, y1, x2, y2, ' stroke-width="' + w + '" ' + ink("stroke", hex) + (extra || "")); }
  function arrow(x1, y1, x2, y2, hex, w) {
    var a = Math.atan2(y2 - y1, x2 - x1), p = [0.42, -0.42].map(function (s) { return (x2 - 7 * Math.cos(a + s)).toFixed(2) + "," + (y2 - 7 * Math.sin(a + s)).toFixed(2); });
    if (Math.hypot(x2 - x1, y2 - y1) < 3) return "";
    return stroke(x1, y1, x2 - 5 * Math.cos(a), y2 - 5 * Math.sin(a), hex, w) + '<polygon ' + ink("fill", hex) + ' points="' + x2.toFixed(2) + "," + y2.toFixed(2) + " " + p.join(" ") + '"/>';
  }
  function parts(i) { return [METAL, HALF[i], TAKE[i], LAST[i]]; }
  function upTo(i, n) { return parts(i).slice(0, n).reduce(function (a, b) { return a + b; }, 0); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = upTo(v.left, v.step), b = upTo(v.right, v.step), p = v.step ? parts(v.right)[v.step - 1] - parts(v.left)[v.step - 1] : 0;
      return { a: a, b: b, gain: p, lead: b - a, say: v.left === v.right ? "same" : ["start", "metal", "atoms", "electron", "crystal"][v.step] };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi";
      function Y(e) { return ZERO - K * e; }
      function sign(e, d) { return (e > 0 ? "+" : e < 0 ? "−" : "") + t.num(Math.abs(e), d); }
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', line("grid", 8, ZERO, W - 8, ZERO));
      [[v.left, 24], [v.right, 252]].forEach(function (s) {
        var e = 0, x = s[1], p = parts(s[0]), hex = HUE[s[0]], X = NAME[s[0]];
        out.push(text("lab", x + 92, 18, "Na + ½ " + X + "₂"), stroke(x, ZERO, x + 46, ZERO, "#334155", 2.2));
        p.slice(0, v.step).forEach(function (q, k) {
          var now = k === v.step - 1, u = x + 24 + 44 * k, col = q > 0 ? "#0284C7" : "#B45309";
          out.push(arrow(u, Y(e), u, Y(e + q), now ? col : "#6B7280", now ? 3 : 1.6));
          out.push(text("lab", u + (k === 0 ? 6 : 7), Y(e + q / 2) + (k === 1 ? 3 : 4), sign(q, 1), "start"));
          e += q;
          out.push(stroke(u - 20, Y(e), u + 46, Y(e), k === 3 ? hex : "#334155", k === 3 ? 3.4 : 2.2));
        });
        out.push(text("lab", x + 92, H - 8, (vi ? "đang ở " : "now at ") + sign(e, 0) + " kJ/mol"));
      });
      if (!v.step) out.push(text("num", W / 2, ZERO + 18, vi ? "các nguyên tố" : "the elements"));
      return out.join("");
    },
  };
})());
