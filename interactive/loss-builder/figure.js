/* A1, chapter 2: four steps, each one with its yield, and what is left after each. The still picture is figs/A1/a1-02-loss-builder.py. */
chbFigure("loss-builder", (function () {
  var W = 420, H = 214, X0 = 34, Y0 = 170, K = 1.3, DX = 78, BLUE = "#1D4ED8", BAD = "#B45309";
  function text(c, x, y, s, anchor, more) {
    return '<text class="' + c + '"' + (more || "") + ' x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function rect(x, y, w, h, more) {
    return '<rect x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" width="' + w.toFixed(1) + '" height="' + h.toFixed(1) + '" ' + more + "/>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var all = [v.a, v.b, v.c, v.d], end = all.reduce(function (x, s) { return x * s / 100; }, 100), worst = Math.min.apply(null, all);
      return { end: end, lost: 100 - end, say: worst === 100 ? "all" : worst < 85 ? "bad" : end >= 95 ? "good" : "add" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [rect(0, 0, W, H, 'class="bg"')], x = 100, before, steps = [null, v.a, v.b, v.c, v.d], worst = Math.min(v.a, v.b, v.c, v.d);
      out.push('<path class="ref" d="M' + X0 + " " + (Y0 - 100 * K) + "L" + (W - 14) + " " + (Y0 - 100 * K) + '"/>', text("num", X0 - 6, Y0 - 100 * K + 3.5, "100", "end"), text("num", X0 - 6, Y0 + 3.5, "0", "end"));
      steps.forEach(function (s, j) {
        var at = X0 + 12 + DX * j, colour = s !== null && s === worst && s < 85 ? BAD : BLUE;
        before = x;
        if (s !== null) x = x * s / 100;
        if (before > x) out.push(rect(at, Y0 - K * before, 46, K * (before - x), 'class="ref"'));
        out.push(rect(at, Y0 - K * x, 46, K * x, 'fill="' + colour + '" fill-opacity="' + (j ? "0.55" : "0.25") + '"'));
        out.push(text("lab", at + 23, Y0 - K * before - 6, x.toFixed(1)));
        out.push(text("lab", at + 23, Y0 + 16, s === null ? (vi ? "bắt đầu" : "start") : "× " + s + " %"));
      });
      out.push('<path class="axis" d="M' + X0 + " " + Y0 + "L" + (W - 14) + " " + Y0 + '"/>');
      out.push(text("lab", W / 2, H - 8, vi ? "mỗi bước giữ lại bao nhiêu của phần đến với nó" : "how much each step lets pass of what comes to it"));
      return out.join("");
    },
  };
})());
