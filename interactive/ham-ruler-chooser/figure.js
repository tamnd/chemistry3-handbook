/* O3, chapter 7: two closed sets on three rulers. Benzyl chlorides with water at 60 °C (data/O3/benzyl-chlorides) and the acid strength of
   nine phenols. A guest without a sigma minus of its own keeps its sigma. The still picture is figs/O3/o3-07-three-rulers.py. */
chbFigure("ham-ruler-chooser", (function () {
  var W = 460, H = 306, X0 = 48, X1 = 440, Y0 = 250, Y1 = 34, VI = false, LINE = "#0F6868", META = "#4C5FA8", PARA = "#B45309", LOW = 0, HIGH = 1, LETTER = "k";
  // place, guest, [sigma, sigma plus, sigma minus], lg(k/k0) or lg(K/K0)
  var SETS = [[
    ["", "H", [0.0, 0, 0.0], 0.0],
    ["m", "CH3", [-0.07, -0.07, -0.07], 0.0773],
    ["p", "CH3", [-0.17, -0.31, -0.17], 0.93958],
    ["m", "Br", [0.39, 0.41, 0.39], -0.69616],
    ["p", "Br", [0.23, 0.15, 0.23], -0.29543],
    ["m", "CN", [0.57, 0.56, 0.57], -0.87365],
    ["p", "CN", [0.62, 0.66, 0.88], -0.89972]], [
    ["", "H", [0.0, 0, 0.0], 0.0],
    ["m", "OCH3", [0.12, 0.05, 0.12], 0.342],
    ["m", "Cl", [0.37, 0.4, 0.37], 0.875],
    ["m", "Br", [0.39, 0.41, 0.39], 0.963],
    ["m", "CN", [0.57, 0.56, 0.57], 1.386],
    ["m", "NO2", [0.71, 0.67, 0.71], 1.634],
    ["p", "Cl", [0.23, 0.11, 0.25], 0.574],
    ["p", "CN", [0.62, 0.66, 0.88], 2.027],
    ["p", "NO2", [0.78, 0.79, 1.23], 2.838]]];
  var SAY = [["one", "reason", "wrong"], ["two", "wrong", "reason2"]], NAMES = ["σ", "σ⁺", "σ⁻"];

  function X(s) { return X0 + (X1 - X0) * (s + 0.4) / 1.75; }
  function Y(v) { return Y0 - (Y0 - Y1) * (v - LOW) / (HIGH - LOW); }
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
    out.push(text("lab", (X0 + X1) / 2, Y0 + 34, xname), text("lab", X0 - 4, Y1 - 12, 'lg(<tspan class="it">' + LETTER + '</tspan>/<tspan class="it">' + LETTER + '</tspan><tspan dy="3" font-size="75%">0</tspan><tspan dy="-3">)</tspan>', "start"));
  }
  function best(v) { return fit(SETS[v.set].map(function (q) { return q[2][v.ruler]; }), SETS[v.set].map(function (q) { return q[3]; })); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var f = best(v);
      return { slope: f.slope, error: f.error, r2: f.r2, say: SAY[v.set][v.ruler] };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], f = best(v), a, b;
      VI = t.lang === "vi";
      LETTER = v.set ? "K" : "k";
      LOW = v.set ? -1 : -1.4;
      HIGH = v.set ? 3.4 : 1.4;
      plane(out, [-0.4, 0, 0.4, 0.8, 1.2], v.set ? [-1, 0, 1, 2, 3] : [-1, 0, 1], NAMES[v.ruler], t);
      a = -0.36;
      b = v.set ? 1.28 : 0.75;
      if (v.set) a = Math.max(a, (LOW + 0.1 - f.height) / f.slope);
      out.push(line("", X(a), Y(f.height + a * f.slope), X(b), Y(Math.min(HIGH, f.height + b * f.slope)), ' stroke-width="2.2" ' + ink("stroke", LINE)));
      SETS[v.set].forEach(function (q) {
        var x = X(q[2][v.ruler]), y = Y(q[3]), far = q[0] === "p" && (v.set ? q[1] === "CN" || q[1] === "NO2" : q[1] === "CH3");
        out.push('<circle r="4.6" cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" ' + (q[0] ? ink("fill", q[0] === "p" ? PARA : META) : 'class="dot"') + "/>");
        if (far) out.push(v.set ? text("num", x - 9, y - 3, guest(q[0], q[1]), "end") : text("num", x + 9, y - 3, guest(q[0], q[1]), "start"));
      });
      out.push('<circle r="4.6" cx="' + (X0 + 12) + '" cy="' + (H - 10) + '" ' + ink("fill", META) + '/><circle r="4.6" cx="' + (X0 + 92) + '" cy="' + (H - 10) + '" ' + ink("fill", PARA) + "/>");
      out.push(text("num", X0 + 22, H - 6, '<tspan class="it">meta</tspan>', "start"), text("num", X0 + 102, H - 6, '<tspan class="it">para</tspan>', "start"));
      return out.join("");
    },
  };
})());
