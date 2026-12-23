/* P4, chapter 14: one minute of a real record and a level that the reader moves; see figure.yaml. The colours are those of the
   volume (figs/P4/_p4.py). */
chbFigure("count-the-rounds", (function () {

  var W = 460, H = 226;
  var T0 = 600.1, DT = 0.2;                       // s; run 1 of data/P4/bz-cell, means over 0.2 s in mV
  var U = [
    601.4, 607.1, 619.7, 654.6, 698.5, 715.6, 723.3, 716.2, 693, 662.7, 646.9, 634.8, 620.4, 610.4, 605.7, 602.3, 598.2, 592.5, 590.5, 588.8, 589.6, 589.4,
    588.1, 592.6, 603, 609.5, 610.7, 610.4, 612.7, 634.1, 668.9, 707.6, 718.6, 719.1, 709.8, 685.2, 661.6, 639.7, 627, 619.5, 610.1, 605.9, 600.5, 595.1,
    591.7, 590.8, 588.5, 586, 584.9, 585, 588.5, 591.7, 592.2, 593.9, 603.5, 646.3, 691.3, 712.9, 718.4, 709.5, 686.4, 669.1, 650, 633.4, 621.1, 613.5,
    608.7, 603.3, 597.4, 594.3, 590.8, 590.5, 588.2, 585.6, 586.3, 593.3, 604, 608.1, 613.1, 611.1, 622.5, 656.3, 697.9, 712.4, 716, 711.3, 689.1, 665,
    642.9, 626.7, 616.6, 609.9, 605.1, 598.5, 594.8, 592.1, 591.4, 590.1, 587.2, 585.6, 585.1, 589.4, 595.9, 600.1, 602.6, 608.3, 638.3, 677.5, 705.4, 717.8,
    716.8, 699.2, 682.3, 659.7, 639, 625.9, 616.9, 610.3, 604, 597, 595, 591.5, 590.9, 589.4, 586.7, 588.3, 592.3, 595.7, 596.6, 597.5, 597.3, 599.8,
    604.5, 633.2, 680.6, 703.2, 717.1, 717, 698.2, 671.4, 650.7, 635.9, 624.8, 618.3, 609.1, 602.8, 598.8, 596.1, 593.8, 589.3, 586.6, 583.7, 585.5, 587.9,
    589.8, 592.1, 598.4, 628.1, 669.9, 699.5, 714.4, 716.6, 700.1, 680.2, 658.9, 637.5, 625.4, 616.6, 610.3, 603.6, 596.3, 594.2, 590.9, 591.1, 590.3, 588.4,
    587.9, 586.7, 587.5, 589.1, 593.8, 600.3, 607.4, 618.5, 653.3, 693.1, 712.4, 721.6, 718.1, 696.9, 668.4, 647.3, 630.6, 620.2, 612.6, 605.2, 599.3, 596,
    594.7, 592.1, 587.6, 585.6, 584.5, 586.6, 590.4, 593.5, 594.2, 597, 608.1, 625.5, 661.6, 697.6, 717.5, 722.8, 716.1, 694.2, 664.2, 643.5, 631.4, 621.5,
    612.4, 603.2, 600.1, 596.5, 593, 590.3, 586.4, 585.7, 586.4, 590.4, 592.9, 597.8, 602.5, 605.4, 609.5, 619.9, 654.8, 690.2, 712.1, 720.9, 718.7, 697.1,
    672, 652.5, 633.8, 621.6, 613.7, 605.5, 601.1, 598.2, 595.6, 590.3, 587.6, 586.5, 588, 587.9, 586.6, 587.2, 590, 597.3, 610.8, 638, 677.4, 707.6,
    718.3, 714, 696, 668.1, 647.6, 634, 624.7, 615.4, 605.7, 602.5, 599.2, 595.3, 592.7, 589.3, 586.7, 585.3, 586.4, 587.1, 590.9, 596.9, 598.6, 603.8,
    608.9, 615.5, 645, 683, 706.5, 718.7, 716.3, 704, 679.6, 654.4, 635.8, 624.3, 613.7, 607.1];
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>";
  }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line' + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function dot(x, y, r, hex, extra) { return '<circle r="' + r.toFixed(2) + '" ' + ink("fill", hex) + ' cx="' + x.toFixed(2) + '" cy="' + y.toFixed(2) + '"' + (extra || "") + "/>"; }
  // a plane with axes: box = [left, top, right, bottom], x and y from the first to the last tick
  function plane(out, box, xs, ys, xname, yname, t, digits) {
    var x0 = xs[0], x1 = xs[xs.length - 1], y0 = ys[0], y1 = ys[ys.length - 1];
    function X(x) { return box[0] + (box[2] - box[0]) * (x - x0) / (x1 - x0); }
    function Y(y) { return box[3] - (box[3] - box[1]) * (y - y0) / (y1 - y0); }
    ys.forEach(function (y) { if (y !== y0) out.push(line("grid", box[0], Y(y), box[2], Y(y))); out.push(text("num", box[0] - 6, Y(y) + 3.5, t.num(y, digits || 0), "end")); });
    xs.forEach(function (x) { if (x !== x0) out.push(line("grid", X(x), box[1], X(x), box[3])); out.push(text("num", X(x), box[3] + 14, t.num(x, 0))); });
    out.push(line("axis", box[0], box[3], box[2] + 8, box[3]), line("axis", box[0], box[3], box[0], box[1] - 8));
    out.push(text("lab", box[2] + 8, box[3] + 30, xname, "end"), text("lab", box[0] + 6, box[1] - 5, yname, "start"));
    return { X: X, Y: Y, curve: function (f, a, b, hex, w) {
      var pts = [], i, x;
      for (i = 0; i <= 120; i++) { x = a + (b - a) * i / 120; pts.push(t.f2(X(x)) + "," + t.f2(Y(f(x)))); }
      return '<polyline fill="none" stroke-width="' + w + '" ' + ink("stroke", hex) + ' points="' + pts.join(" ") + '"/>';
    } };
  }


  function ups(level) {
    var out = [], i;
    for (i = 1; i < U.length; i++) if (U[i - 1] < level && U[i] >= level) out.push(T0 + DT * (i - 1 + (level - U[i - 1]) / (U[i] - U[i - 1])));
    return out;
  }
  function model(v) {
    var c = ups(v.level), n = c.length;
    return { n: n, period: n > 1 ? (c[n - 1] - c[0]) / (n - 1) : 0, say: n === 12 ? "good" : n > 8 ? "low" : n > 0 ? "peaks" : "none" };
  }

  return {
    view: "0 0 " + W + " " + H,
    model: model,
    draw: function (v, m, t) {
      var out = [];
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      var f = plane(out, [46, 26, 424, 184], [600, 610, 620, 630, 640, 650, 660], [560, 600, 640, 680, 720, 760], '<tspan class="it">t</tspan> (s)', '<tspan class="it">U</tspan> (mV)', t);
      out.push('<polyline fill="none" stroke-width="1.4" ' + ink("stroke", "#B45309") + ' points="' + U.map(function (u, i) { return t.f2(f.X(T0 + DT * i)) + "," + t.f2(f.Y(u)); }).join(" ") + '"/>');
      out.push(line("", f.X(600), f.Y(v.level), f.X(660), f.Y(v.level), ' stroke-width="1.4" ' + ink("stroke", "#BE123C")));
      ups(v.level).forEach(function (x) { out.push(dot(f.X(x), f.Y(v.level), 2.8, "#BE123C")); });
      return out.join("");
    },
  };
})());
