/* P1, chapter 9: two elements choose a place in the triangle of bonding. The electronegativities are those of Batsanov
   (2022), Table 1, and the two borders those of Sproul (2020), the same as in figs/P1/_p1_09.py; see figure.yaml. */
chbFigure("walk-in-the-triangle", (function () {
  var W = 400, H = 300, METAL = "#B8693D", IONS = "#4C78A8", SHARED = "#2E8B6F";
  var E = [["Cs", 0.77], ["K", 0.81], ["Na", 0.89], ["Li", 0.90], ["Ca", 1.17], ["Mg", 1.31], ["Fe", 1.35], ["Cu", 1.48],
           ["Al", 1.64], ["Zn", 1.64], ["Ga", 1.83], ["B", 1.90], ["Si", 1.98], ["Ge", 2.09], ["As", 2.27], ["P", 2.32],
           ["C", 2.37], ["S", 2.65], ["I", 2.68], ["N", 2.85], ["Br", 2.88], ["Cl", 2.98], ["O", 3.32], ["F", 3.78]];
  var LOW = 0.77, TOP = 3.78, METAL_BELOW = 2.10, IONS_BELOW = 1.64, NEAR = 0.1;
  var X0 = 34, SX = 112, Y0 = 186, SY = 54;
  var WORDS = {
    en: { corner: ["metallic", "ionic", "covalent"], rows: ["the solid conducts", "the melt conducts", "under a blow", "small molecules"],
      metal: ["yes", "yes", "it bends", "no"], ions: ["no", "yes", "it splits", "no"], shared: ["mostly no", "mostly no", "both occur", "often"],
      mean: "mean", diff: "difference" },
    vi: { corner: ["kim loại", "ion", "cộng hoá trị"], rows: ["chất rắn dẫn điện", "chất nóng chảy dẫn điện", "khi bị đập", "phân tử nhỏ"],
      metal: ["có", "có", "uốn cong", "không"], ions: ["không", "có", "nứt vỡ", "không"], shared: ["phần lớn không", "phần lớn không", "có cả hai", "thường có"],
      mean: "trung bình", diff: "hiệu" }
  };

  function X(m) { return X0 + SX * (m - 0.6); }
  function Y(d) { return Y0 - SY * d; }
  function at(low, top) { return X((low + top) / 2).toFixed(1) + "," + Y(top - low).toFixed(1); }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 74%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, more) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '" ' + (more || "") + ">" + s + "</text>";
  }
  function field(points, hex) { return '<polygon points="' + points.join(" ") + '" fill="' + hex + '" fill-opacity="0.18"/>'; }
  function line(p, q, cls) {
    p = p.split(","); q = q.split(",");
    return '<line class="' + cls + '" x1="' + p[0] + '" y1="' + p[1] + '" x2="' + q[0] + '" y2="' + q[1] + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = E[v.a - 1], b = E[v.b - 1], low = Math.min(a[1], b[1]), top = Math.max(a[1], b[1]);
      var place = top < METAL_BELOW ? "metal" : low < IONS_BELOW ? "ions" : "shared";
      var edge = Math.abs(top - METAL_BELOW) < NEAR || (top >= METAL_BELOW && Math.abs(low - IONS_BELOW) < NEAR);
      return { a: a[0], b: b[0], mean: (low + top) / 2, difference: top - low, place: place, say: edge ? "edge" : place };
    },
    draw: function (v, m, t) {
      var out = [], w = WORDS[t.lang === "vi" ? "vi" : "en"], low = m.mean - m.difference / 2, top = m.mean + m.difference / 2, i, x, y;
      var hex = { metal: METAL, ions: IONS, shared: SHARED }[m.place];
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push(field([at(LOW, LOW), at(METAL_BELOW, METAL_BELOW), at(LOW, METAL_BELOW)], METAL));
      out.push(field([at(LOW, METAL_BELOW), at(IONS_BELOW, METAL_BELOW), at(IONS_BELOW, TOP), at(LOW, TOP)], IONS));
      out.push(field([at(METAL_BELOW, METAL_BELOW), at(TOP, TOP), at(IONS_BELOW, TOP), at(IONS_BELOW, METAL_BELOW)], SHARED));
      out.push(line(at(LOW, METAL_BELOW), at(METAL_BELOW, METAL_BELOW), "ref"));
      out.push(line(at(IONS_BELOW, METAL_BELOW), at(IONS_BELOW, TOP), "ref"));
      out.push(line(at(LOW, LOW), at(TOP, TOP), "axis"), line(at(LOW, LOW), at(LOW, TOP), "axis"), line(at(TOP, TOP), at(LOW, TOP), "axis"));
      out.push(text("lab", X(LOW), Y0 + 32, w.corner[0], "start", ink("fill", METAL)));
      out.push(text("lab", X((LOW + TOP) / 2) + 12, Y(TOP - LOW) + 2, w.corner[1], "start", ink("fill", IONS)));
      out.push(text("lab", X(TOP), Y0 + 32, w.corner[2], "end", ink("fill", SHARED)));
      // the two elements on the base, and the two ways up to their meeting point
      out.push('<g stroke-width="1.3" ' + ink("stroke", hex) + ">" + line(at(low, low), at(low, top), "") + line(at(top, top), at(low, top), "") + "</g>");
      x = X(low); y = X(top);
      var first = E[v.a - 1][1] <= E[v.b - 1][1] ? m.a : m.b, second = first === m.a ? m.b : m.a;
      if (y - x < 22) { x -= (22 - (y - x)) / 2; y = x + 22; }
      if (m.a === m.b) out.push(text("lab", X(low), Y0 + 15, m.a));
      else out.push(text("lab", x, Y0 + 15, first), text("lab", y, Y0 + 15, second));
      out.push('<circle class="dot" r="2.6" cx="' + t.f2(X(low)) + '" cy="' + Y0 + '"/><circle class="dot" r="2.6" cx="' + t.f2(X(top)) + '" cy="' + Y0 + '"/>');
      out.push('<circle r="5.5" stroke="#fff" stroke-width="1.2" ' + ink("fill", hex) + ' cx="' + t.f2(X(m.mean)) + '" cy="' + t.f2(Y(m.difference)) + '"/>');
      // what to expect from a solid in this region: two columns in English, one in Vietnamese, where the lines are longer
      for (i = 0; i < 4; i++) {
        out.push(text("lab", t.lang !== "vi" && i % 2 ? 210 : 14, t.lang === "vi" ? 238 + 18 * i : 246 + 22 * (i >> 1), w.rows[i] + ": " + w[m.place][i], "start", m.say === "edge" ? 'opacity="0.55"' : ""));
      }
      return out.join("");
    }
  };
})());
