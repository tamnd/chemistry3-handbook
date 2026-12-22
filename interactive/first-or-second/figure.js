/* P2, chapter 6: a reaction of order 1 or 2. Left, the curve with its first two half-lives; right, the graph that is
   straight for this order, ln c or 1/c, and dashed the same graph for the other order with the same first half-life.
   The numbers are computed; see figure.yaml. The two colours are those of the still picture, mixed with the ink of the
   page so that they are light on a dark page. */
chbFigure("first-or-second", (function () {
  var W = 400, H = 226, COLOR = { 1: "#0F6868", 2: "#7B2D8B" };
  var K1 = 0.09002401104994329, K2 = K1 / Math.LN2 / 10;      // 1/min and L/(mmol min): 7.70 min for 10 mmol/L
  var X0 = 34, Y0 = 186, Y1 = 24, WIDE = 158, X2 = 228, END = 40;

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 74%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function line(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"/>';
  }
  function left(order, c0, h, t) { return order === 1 ? c0 * Math.pow(0.5, t / h) : c0 / (1 + t / h); }
  function plot(x0, low, top, ticks, words, name) {           // axes of a graph with 0 to 40 min; the map to the page
    var X = function (t) { return x0 + WIDE * t / END; }, Y = function (y) { return Y0 - (Y0 - Y1) * (y - low) / (top - low); };
    var out = [];
    ticks.forEach(function (y, i) {
      out.push(line("grid", x0, Y(y), x0 + WIDE, Y(y)), text("num", x0 - 5, Y(y) + 3.5, words[i], "end"));
    });
    [0, 10, 20, 30, 40].forEach(function (t) {
      out.push(line("tick", X(t), Y0, X(t), Y0 + 4), text("num", X(t), Y0 + 15, t));
    });
    out.push(line("axis", x0, Y0, x0 + WIDE + 6, Y0), line("axis", x0, Y0, x0, Y1 - 8));
    out.push(text("lab", x0 + WIDE + 6, Y0 + 31, '<tspan class="it">t</tspan> (min)', "end"));
    out.push(text("lab", x0 + 6, Y1 - 6, name, "start"));
    return { X: X, Y: Y, axes: out.join("") };
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var one = Math.LN2 / (K1 * v.speed), two = 1 / (K2 * v.speed * v.c0), first = v.order === 1;
      return { h1: first ? one : two, h2: first ? one : 2 * two, say: first ? "first" : "second" };
    },
    draw: function (v, m, t) {
      var out = [], first = v.order === 1, vi = t.lang === "vi", other = 3 - v.order;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      function curve(f, order, at, dash) {
        var pts = [], i, s, y;
        for (i = 0; i <= 160; i++) {
          s = i / 4;
          y = f.Y(at(left(order, v.c0, m.h1, s)));
          if (y > Y0 + 0.01 || y < Y1 - 4) break;
          pts.push(t.f2(f.X(s)) + "," + t.f2(y));
        }
        return '<polyline fill="none" stroke-width="' + (dash ? 1.1 : 2) + '" ' + (dash ? 'stroke-dasharray="4 3" ' : "") +
          ink("stroke", COLOR[order]) + ' points="' + pts.join(" ") + '"/>';
      }

      // the curve and its two half-lives
      var a = plot(X0, 0, 10, [0, 5, 10], [0, 5, 10], '<tspan class="it">c</tspan> (mmol/L)');
      out.push(a.axes, curve(a, v.order, function (c) { return c; }, false));
      [[0, m.h1, v.c0], [m.h1, m.h2, v.c0 / 2]].forEach(function (s) {
        var from = s[0], to = s[0] + s[1], y = a.Y(s[2] / 2);
        if (to > END) return;
        out.push(line("ref", a.X(from), a.Y(s[2]), a.X(from), y), line("ref", a.X(from), y, a.X(to), y));
        out.push('<circle r="3" ' + ink("fill", COLOR[v.order]) + ' cx="' + t.f2(a.X(to)) + '" cy="' + t.f2(y) + '"/>');
        if (a.Y(0) - y > 16) out.push(text("num", (a.X(from) + a.X(to)) / 2, y + 11, t.num(s[1], 1)));
      });

      // the straight graph of this order, and the other order with the same first half-life
      var low = Math.log(0.25), ticks = first ? [0.3, 1, 3, 10].map(Math.log) : [0, 1, 2];
      var f = first ? plot(X2, low, Math.log(10), ticks, [-1.2, 0, 1.1, 2.3].map(function (x) { return t.num(x, 1); }),
        'ln <tspan class="it">c</tspan>') : plot(X2, 0, 2, ticks, ticks, '1/<tspan class="it">c</tspan> (L/mmol)');
      var at = first ? Math.log : function (c) { return 1 / c; };
      out.push(f.axes, curve(f, other, at, true), curve(f, v.order, at, false));
      function name(order, x, y, s) { return '<text x="' + x + '" y="' + y + '" font-size="11" text-anchor="' + s + '" ' + ink("fill", COLOR[order]) + ">" + (vi ? "bậc " : "order ") + order + "</text>"; }
      var low158 = low + (Math.log(10) - low) * (Y0 - 158) / (Y0 - Y1), meet = (Math.log(v.c0) - low158) * m.h1 / Math.LN2;
      var where = first ? [[1, Math.max(X2 + 42, f.X(Math.min(meet, 38)) - 12).toFixed(1), 162, "end"], [2, X2 + WIDE, 92, "end"]] : [[2, 330, 176, "start"], [1, 330, 60, "end"]];
      where.forEach(function (w) { out.push(name(w[0], w[1], w[2], w[3])); });
      return out.join("");
    },
  };
})());
