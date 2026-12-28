/* T3, chapter 10: the loop of steel and electricity, one round at a time. See figure.yaml. */
chbFigure("lca-round-and-round", (function () {
  var W = 460, H = 300, X = 20, K = 400 / 6, HEAT = "#B91C1C", ROUND = "#6D28D9";
  function ink(hex) { return "color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function text(x, y, s, anchor, hex) { return '<text class="lab" x="' + x + '" y="' + y + '" text-anchor="' + anchor + '"' + (hex ? ' style="fill:' + ink(hex) + '"' : "") + ">" + s + "</text>"; }
  function run(n) {
    var e = 4, s = 0.5, te = 4, ts = 0.5, all = [4], i, f;
    for (i = 0; i < n; i++) { f = 0.10 * e + 2.0 * s; s = 0.010 * e; e = f; te += e; ts += s; all.push(e); }
    return { kwh: te, steel: ts, all: all };
  }
  function box(x, y, w, s) { return '<rect x="' + x + '" y="' + y + '" width="' + w + '" height="34" rx="5" class="axis" style="fill:none"/>' + text(x + w / 2, y + 22, s, "middle"); }
  function head(x, y, dx, hex) { return '<path d="M' + x + " " + y + "l" + -7 * dx + " -4v8z" + '" style="fill:' + ink(hex) + '"/>'; }
  function decimals(s, t) {                                   // in Vietnamese a number in a label has a decimal comma
    return t.lang === "vi" ? s.replace(/>[^<>]+</g, function (w) { return w.replace(/(\d)\.(?=\d)/g, "$1,"); }) : s;
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var r = run(v.step);
      return { kwh: r.kwh, steel: r.steel, climate: 0.4 * r.kwh + 1.6 * r.steel + 0.1, say: v.step === 0 ? "start" : v.step < 4 ? "moves" : "still" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", r = run(v.step), x = X, i, w, end = X + 5.6818 * K;
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      out += box(20, 34, 120, vi ? "nhà máy điện" : "power station") + box(320, 34, 120, vi ? "nhà máy thép" : "steel works") + box(170, 112, 120, vi ? "xưởng" : "workshop");
      out += '<path d="M140 44H313M320 60H147" style="fill:none;stroke:' + ink(ROUND) + ';stroke-width:1.8"/>' + head(320, 44, 1, ROUND) + head(140, 60, -1, ROUND);
      out += text(230, 36, vi ? "2.0 kWh cho 1 kg thép" : "2.0 kWh for 1 kg of steel", "middle", ROUND) + text(230, 78, vi ? "0.010 kg thép cho 1 kWh" : "0.010 kg of steel for 1 kWh", "middle", ROUND);
      out += '<path d="M80 68V129H163" style="fill:none;stroke:' + ink(HEAT) + ';stroke-width:1.8"/>' + head(170, 129, 1, HEAT) + '<path class="axis" d="M380 68V129H297" style="fill:none"/><path d="M290 129l7 -4v8z" style="fill:var(--ink, #1a1a1a)"/>';
      out += text(125, 122, "4.0 kWh", "middle") + text(335, 122, "0.50 kg", "middle");
      out += text(X, 178, (vi ? "điện sau " : "electricity after ") + v.step + (vi ? " vòng, kWh" : v.step === 1 ? " round, in kWh" : " rounds, in kWh"), "start");
      for (i = 0; i < r.all.length; i++) {
        w = r.all[i] * K;
        out += '<rect x="' + t.f2(x) + '" y="188" width="' + t.f2(w) + '" height="32" style="fill:' + (i ? ROUND : HEAT) + ";fill-opacity:" + (i % 2 ? ".32" : ".18") + ";stroke:" + ink(i ? ROUND : HEAT) + '"/>';
        if (i < 2) out += text(Math.round(x + w / 2), 209, r.all[i].toFixed(2), "middle");
        x += w;
      }
      out += '<path class="axis" d="M' + t.f2(end) + ' 180V228" style="stroke-width:2"/>' + text(Math.round(end), 244, "5.68", "middle");
      out += text(X, 268, (vi ? "vòng này thêm " : "this round adds ") + (v.step ? r.all[v.step].toFixed(4) : "0") + " kWh", "start", ROUND);
      return decimals(out + text(X, 288, vi ? "Số tròn của chúng tôi." : "Our round numbers.", "start"), t);
    }
  };
})());
