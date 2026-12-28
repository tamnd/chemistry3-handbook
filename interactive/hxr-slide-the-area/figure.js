/* T2, chapter 7: the temperatures along the wall for co-flow (left) and counter-flow (right). Hot water enters with 60 °C, cold water with 20 °C. */
chbFigure("hxr-slide-the-area", (function () {
  var W = 440, H = 232, WIDE = 168, STEPS = 40, HOT = 60, COLD = 20;

  function py(temp) { return 40 + 3 * (HOT - temp); }
  function counter(n, r) {
    var e = Math.exp(-n * (1 - r));
    return Math.abs(r - 1) < 1e-9 ? n / (1 + n) : (1 - e) / (1 - r * e);
  }
  function along(n, r) { return (1 - Math.exp(-n * (1 + r))) / (1 + r); }
  function clean(x, vi) { return vi ? x.replace(".", ",") : x; }

  /* The two temperatures at the share x of the wall. The flow of the hot water is 1, the wall has the size a in the same unit. */
  function at(x, a, f, against, share) {
    var small = Math.min(1, f), q = share * small * (HOT - COLD), k, d, given;
    if (against) {
      k = a * (1 - 1 / f);
      d = HOT - COLD - q / f;
      given = Math.abs(k) < 1e-9 ? a * d * x : a * d * (1 - Math.exp(-k * x)) / k;
      return [HOT - given, HOT - given - d * Math.exp(-k * x)];
    }
    k = a * (1 + 1 / f);
    given = a === 0 ? 0 : a * (HOT - COLD) * (1 - Math.exp(-k * x)) / k;
    return [HOT - given, COLD + given / f];
  }

  function panel(left, title, exit, share, v, against, t, vi) {
    var out = [], hot = "", cold = "", k, p, x;
    [20, 40, 60].forEach(function (deg) {
      out.push('<line class="grid" x1="' + left + '" y1="' + py(deg) + '" x2="' + (left + WIDE) + '" y2="' + py(deg) + '"/>');
      out.push('<text class="num" x="' + (left - 6) + '" y="' + (py(deg) + 3.5) + '" text-anchor="end">' + deg + "</text>");
    });
    out.push('<line class="axis" x1="' + left + '" y1="32" x2="' + left + '" y2="180"/>');
    out.push('<line class="axis" x1="' + left + '" y1="180" x2="' + (left + WIDE) + '" y2="180"/>');
    for (k = 0; k <= STEPS; k++) {
      p = at(k / STEPS, v.area, v.flow, against, share);
      x = t.f2(left + WIDE * k / STEPS);
      hot += (k ? "L" : "M") + x + " " + t.f2(py(p[0]));
      cold += (k ? "L" : "M") + x + " " + t.f2(py(p[1]));
    }
    out.push('<path class="path" d="' + hot + '"/><path class="line" d="' + cold + '"/>');
    out.push('<circle class="dot-a" r="4" cx="' + left + '" cy="' + py(HOT) + '"/>');
    out.push('<circle class="dot" r="4" cx="' + (against ? left + WIDE : left) + '" cy="' + py(COLD) + '"/>');
    out.push('<text class="lab" x="' + (left + 6) + '" y="33" text-anchor="start">' + (vi ? "nước nóng →" : "hot →") + "</text>");
    out.push('<text class="lab" x="' + (against ? left + WIDE - 2 : left + 6) + '" y="174" text-anchor="' + (against ? "end" : "start") + '">'
      + (against ? (vi ? "← nước lạnh" : "← cold") : (vi ? "nước lạnh →" : "cold →")) + "</text>");
    out.push('<text class="lab" x="' + (left + WIDE / 2) + '" y="14" text-anchor="middle">' + title + "</text>");
    out.push('<text class="lab" x="' + (left + WIDE / 2) + '" y="199" text-anchor="middle">' + (vi ? "nước lạnh ra ở " : "cold leaves with ") + clean(exit.toFixed(1), vi) + " °C</text>");
    out.push('<rect class="fill-grid" x="' + left + '" y="210" width="' + WIDE + '" height="10"/>');
    out.push('<rect class="fill-a" x="' + left + '" y="210" width="' + t.f2(WIDE * share) + '" height="10"/>');
    return out.join("");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var small = Math.min(1, v.flow), r = small / Math.max(1, v.flow), n = v.area / small, c = counter(n, r), p = along(n, r), q = 40 * small;
      return {
        co: COLD + p * q / v.flow, against: COLD + c * q / v.flow, back: HOT - c * q, shareco: 100 * p, sharecounter: 100 * c,
        say: v.area === 0 ? "none" : c - p < 0.01 ? "small" : COLD + c * q / v.flow > HOT - c * q ? "pass" : "more",
      };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi";
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'
        + panel(30, vi ? "cùng chiều" : "co-flow", m.co, m.shareco / 100, v, false, t, vi)
        + panel(254, vi ? "ngược chiều" : "counter-flow", m.against, m.sharecounter / 100, v, true, t, vi);
    },
  };
})());
