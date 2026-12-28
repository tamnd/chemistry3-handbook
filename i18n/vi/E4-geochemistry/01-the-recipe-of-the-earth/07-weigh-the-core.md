---
title: Cân cái lõi
source: content/E4-geochemistry/01-the-recipe-of-the-earth/07-weigh-the-core.md
source_hash: 11495cf9
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chưa có người nào làm thử.** Bài thực hành này cần một cây bút chì, một máy tính cầm tay và khoảng 45 phút. Thời gian ấy là phỏng đoán. Đến giờ mới chỉ có một chương trình đã làm nó.

Bây giờ đến lượt bạn. Bốn con số do người khác đo đi vào, và khối lượng riêng của một thứ chưa ai chạm tới đi ra.

::: lab lab:wtc-weigh-the-core (Cân cái lõi) {kind=data data=E4/planet-sheets materials=none}

*Câu hỏi.* Lõi Trái Đất đặc đến mức nào, và câu trả lời thay đổi bao nhiêu nếu một trong các con số hơi sai?

*Trước khi bắt đầu.* Hãy viết ra hai điều bạn đoán. Nếu ranh giới của lõi nằm sâu hơn 100 km, lõi sẽ (đặc hơn / kém đặc hơn). Mức thay đổi vào khoảng ______ phần trăm.

| | Bán kính, km | Khối lượng riêng trung bình, kg/m³ | Bán kính của lõi, km | Số quay $k$ |
| :--- | ---: | ---: | ---: | ---: |
| Trái Đất | 6371 | 5513 | 3481 | 0,3307 |
| Sao Hoả | 3390 | 3934 | 1660 | 0,3644 |

: Các con số cho bài thực hành. Bán kính và khối lượng riêng trung bình lấy từ các bảng số liệu [@nasaplanets2026], số quay từ [@sossi2025; @wikipediainertiafactor2026], và bán kính của lõi từ [@wikipediaoutercore2026; @wikipediamars2026]. Với Sao Hoả, chúng tôi lấy một giá trị ở giữa khoảng.

*Việc của bạn.*

1. Tính $q$, là bán kính của lõi chia cho bán kính của hành tinh. Rồi tính $q^2$, $q^3$ và $q^5$. Giữ bốn chữ số.
2. Tính $u = k/0{,}4$.
3. Tìm lớp manti: $s = (u - q^2)/(1 - q^2)$. Nhân $s$ với khối lượng riêng trung bình.
4. Tìm lõi: $c = \left(1 - s\,(1 - q^3)\right)/q^3$. Nhân $c$ với khối lượng riêng trung bình.
5. Tìm phần khối lượng nằm trong lõi: $c\,q^3$.
6. *Tự kiểm tra.* Tính $c\,q^5 + s\,(1 - q^5)$. Kết quả phải là $u$ như cũ. Nếu không phải, hãy tìm chỗ sai trước khi làm tiếp.
7. Bây giờ cho ranh giới sâu thêm 100 km. Khi đó lõi Trái Đất có bán kính 3381 km. Làm lại các bước từ 1 đến 5.
8. Cho nó cao lên 100 km, tức là 3581 km. Làm lại các bước ấy một lần nữa.
9. Làm các bước từ 1 đến 6 cho Sao Hoả.

*Các câu hỏi.*

- *(a)* Với Trái Đất, bạn được những khối lượng riêng nào?
- *(b)* 100 km làm gì với khối lượng riêng của lõi, và làm gì với phần khối lượng của nó? Bạn đã đoán đúng chưa?
- *(c)* Khối lượng riêng tăng lên còn phần khối lượng giảm xuống. Làm sao cả hai cùng đúng được?
- *(d)* Bạn tìm thấy gì cho Sao Hoả? Giá trị tốt nhất từ các công trình khác là 0,204 ± 0,015 [@sossi2025].
- *(e)* Ranh giới của lõi Trái Đất được biết chính xác đến đâu, và như vậy con số nào trong bốn con số *không* phải là chỗ gây rắc rối?

*Kết quả của chúng tôi, tính bằng một chương trình.*

*(a)* 4150 kg/m³ cho lớp manti và 12 500 cho lõi. Phần khối lượng là 37,0 phần trăm. Ở chữ số thứ ba, bạn có thể lệch vài đơn vị. Đó là do việc làm tròn $q^5$.

*(b)*

| Độ sâu của ranh giới | Lớp manti | Lõi | Phần khối lượng |
| :--- | ---: | ---: | ---: |
| 2790 km | 4120 | 11 980 | 38,6 % |
| 2890 km | 4150 | 12 500 | 37,0 % |
| 2990 km | 4180 | 13 080 | 35,5 % |

: Ba lần tính cho Trái Đất, theo kg/m³.

Ranh giới sai 100 km thì khối lượng riêng của lõi thay đổi 4 đến 5 phần trăm.

*(c)* Cái lõi nhỏ hơn phải làm gần như cùng một công việc trong một chỗ hẹp hơn. Vì thế nó phải đặc hơn. Nhưng nó nằm sát tâm hơn, và ở đó nó hạ số quay xuống tốt hơn. Vì thế chỉ cần ít khối lượng hơn một chút là đủ.

*(d)* 3470 kg/m³ cho lớp manti, 7390 cho lõi, và phần khối lượng là 22 phần trăm. Như thế hơi nhiều, cũng như với Trái Đất, và vì cùng một lí do (@sec:wtc-too-much). Trong một hành tinh nhỏ, sức nén làm được ít hơn, nên sai lệch cũng nhỏ hơn.

*(e)* Ranh giới được biết chính xác đến vài kilômét [@wikipediaoutercore2026]. Nó không phải là chỗ gây rắc rối, khối lượng và số quay cũng không. Chỗ yếu là mô hình chỉ có hai khối lượng riêng.

*Bài này không cho thấy điều gì.* Bài thực hành cho ra một khối lượng riêng, không cho ra nguyên tố nào. Một cái lõi có 12 500 kg/m³ có thể làm bằng nhiều kim loại. Nó làm bằng gì thì phải hỏi những hòn đá từ trời và phép cân bằng ở @sec:wtc-the-rest.
:::

**Thay đổi một điều.** Hãy lấy các con số của Trái Đất và cho $k$ bằng 0,36. Chuyện gì xảy ra với lõi? Và với $k$ nào thì hai khối lượng riêng bằng nhau?
