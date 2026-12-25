/* O3, chapter 7: the nine ethyl benzoates with hydroxide against sigma of the acids (data/O3/ethyl-benzoates). One point can be taken
   out of the fit. The still picture is figs/O3/o3-07-hammett-line-of-the-esters.py. */
chbFigure("ham-take-a-point-away", (function () {
  var W = 460, H = 300, X0 = 48, X1 = 440, Y0 = 250, Y1 = 34, VI = false, LINE = "#0F6868", OUT = "#B45309";
  // place, guest, sigma, lg(k/k0), and where its name stands
  var D = [
    ["p", "OCH3", -0.268351, -0.669184, 1],
    ["p", "CH3", -0.169902, -0.330159, -1],
    ["m", "CH3", -0.068914, -0.151046, 1],
    ["", "H", 0.0, 0.0, -1],
    ["p", "F", 0.06127, 0.487452, -1],
    ["p", "Cl", 0.223922, 0.635553, -1],
    ["m", "Cl", 0.372994, 0.869533, 1],
    ["m", "NO2", 0.709237, 1.802108, 1],
    ["p", "NO2", 0.770934, 2.016174, -1]];
  var SAY = ["all", "end", "middle", "middle", "middle", "fluoro", "middle", "middle", "end", "end"];

  function X(s) { return X0 + (X1 - X0) * (s + 0.4) / 1.3; }
  function Y(v) { return Y0 - (Y0 - Y1) * (v + 1) / 3.5; }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra ? " " + extra : "") + ">" + s + "</text>";
  }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line' + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  // the name of a guest with its small numbers: p-NO2
  function guest(p, g) {
    if (g === "H") return VI ? "không có" : "none";
    return (p ? '<tspan class="it">' + p + "</tspan>-" : "") + g.replace(/\d/g, function (d) { return '<tspan dy="3" font-size="75%">' + d + "</tspan>"; });
  }
  // the best line: slope, its standard error, the height at zero and R squared
  function fit(x, y) {
    var n = x.length, mx = 0, my = 0, sxx = 0, sxy = 0, syy = 0, left, k;
    for (k = 0; k < n; k++) { mx += x[k] / n; my += y[k] / n; }
    for (k = 0; k < n; k++) { sxx += (x[k] - mx) * (x[k] - mx); sxy += (x[k] - mx) * (y[k] - my); syy += (y[k] - my) * (y[k] - my); }
    left = syy - sxy * sxy / sxx;
    return { slope: sxy / sxx, error: Math.sqrt(left / (n - 2) / sxx), height: my - sxy / sxx * mx, r2: 1 - left / syy };
  }
  function plane(out, xs, ys, xname, t) {
    var i;
    for (i = 0; i < ys.length; i++) out.push(line("grid", X0, Y(ys[i]), X1, Y(ys[i])), text("num", X0 - 7, Y(ys[i]) + 4, t.num(ys[i], 0), "end"));
    for (i = 0; i < xs.length; i++) out.push(line("grid", X(xs[i]), Y0, X(xs[i]), Y1), text("num", X(xs[i]), Y0 + 16, t.num(xs[i], xs[i] ? 1 : 0)));
    out.push(line("axis", X0, Y0, X1 + 6, Y0), line("axis", X0, Y0, X0, Y1 - 6));
    out.push(text("lab", (X0 + X1) / 2, Y0 + 34, xname), text("lab", X0 - 4, Y1 - 12, 'lg(<tspan class="it">k</tspan>/<tspan class="it">k</tspan><tspan dy="3" font-size="75%">0</tspan><tspan dy="-3">)</tspan>', "start"));
  }
  function best(gone) {
    var d = D.filter(function (q, k) { return k !== gone - 1; });
    return fit(d.map(function (q) { return q[2]; }), d.map(function (q) { return q[3]; }));
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var f = best(v.gone);
      return { slope: f.slope, error: f.error, r2: f.r2, say: SAY[v.gone] };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], f = best(v.gone), all = best(0);
      VI = t.lang === "vi";
      plane(out, [-0.4, -0.2, 0, 0.2, 0.4, 0.6, 0.8], [-1, 0, 1, 2], "σ", t);
      function draw(q, extra) { return line("", X(-0.36), Y(q.height - 0.36 * q.slope), X(0.88), Y(q.height + 0.88 * q.slope), extra); }
      if (v.gone) out.push(draw(all, ' stroke-width="1.2" stroke-dasharray="5 4" stroke="currentColor" stroke-opacity="0.5"'));
      out.push(draw(f, ' stroke-width="2.2" ' + ink("stroke", LINE)));
      D.forEach(function (q, k) {
        var x = X(q[2]), y = Y(q[3]), gone = k === v.gone - 1;
        out.push('<circle r="5" cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" ' + (gone ? 'fill="none" stroke-width="2" ' + ink("stroke", OUT) : 'class="dot"') + "/>");
        out.push(text("num", x + 10 * q[4], y + (q[4] > 0 ? 12 : -2), guest(q[0], q[1]), q[4] > 0 ? "start" : "end", gone ? ink("fill", OUT) : ""));
      });
      return out.join("");
    },
  };
})());
