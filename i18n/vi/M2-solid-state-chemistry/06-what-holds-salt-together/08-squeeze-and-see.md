---
title: Nén rồi xem
source: content/M2-solid-state-chemistry/06-what-holds-salt-together/08-squeeze-and-see.md
source_hash: 2747903a
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chưa có người nào làm thử.** Bài thực hành này cần một cây bút chì, một máy tính bỏ túi, giấy kẻ ô và khoảng 40 phút. Các con số do người khác đo và nằm trong một bảng ai cũng mở được. Ở đây không ai ép gì cả.

## Câu hỏi {#sec:hld-squeeze-question}

Một bảng ghi ở áp suất nào thì muối mất 5, 10, 15 % thể tích của nó. Từ đó bạn có tìm ra lực đẩy giữa hai ion, và năng lượng của cả tinh thể không?

::: lab lab:hld-squeeze (Từ một máy ép đến một số mũ) {kind=data data=squeeze}

**Bảng số liệu.** Muối ở 25 °C [@decker1972]. $V/V_0$ là thể tích, tính bằng phần của thể tích ban đầu. Hàng thứ hai lấy từ tia X: tia đo ô mạng ở trong một máy ép. Hàng thứ ba lấy từ những sóng xung kích chạy qua một tinh thể.

| $V/V_0$ | 0,95 | 0,90 | 0,85 | 0,80 | 0,75 | 0,70 | 0,65 |
| --- | --: | --: | --: | --: | --: | --: | --: |
| Tia X, GPa | 1,4 | 3,2 | 5,8 | 9,3 | 14,1 | 20,2 | 29,0 |
| sóng xung kích, GPa | 1,40 | 3,31 | 5,9 | 9,4 | 14,09 | 20,32 | 29,21 |

Con số cuối của hàng tia X nằm ngoài vùng đã đo.

**Trước hết hãy nhìn.**

1. Ở mỗi thể tích, hai hàng chênh nhau bao nhiêu phần trăm? Nếu có người nói một trong hai hàng sai, bạn có tin không?
2. Vẽ áp suất theo phần thể tích bị mất, $1 - V/V_0$. Có ra một đường thẳng không?

**Tìm chỗ bắt đầu.**

3. Với mỗi cột của hàng tia X, chia áp suất cho phần bị mất. Số đầu tiên là $1{,}4/0{,}05 = \qty{28}{GPa}$.
4. Vẽ bảy số này theo phần bị mất. Kẻ một đường trơn qua bốn số đầu rồi kéo nó lùi về chỗ chưa mất gì. Đọc giá trị ở đó. Đấy là môđun nén khối $B$.
5. Kẻ đường cao nhất và đường thấp nhất mà bạn còn thấy là trung thực. Ghi $B$ kèm theo khoảng của nó.

**Đi đến các ion.**

6. Một mol muối chiếm 27,01 cm³, và phần hút của nó là 861,0 kJ/mol. Tính $n$ bằng @eq:hld-exponent, cho giá trị của bạn và cho cả hai đầu của khoảng.
7. Tính năng lượng $-861{,}0 \times (1-1/n)$ ba lần. Độ không chắc của $B$ làm kết quả thay đổi bao nhiêu?
8. Làm lại bước cuối với @eq:hld-length và @eq:hld-born-mayer-bottom.

:::

## So sánh {#sec:hld-squeeze-compare}

Hãy viết các con số của bạn trước. Các thương ở bước 3 là 28, 32, 39, 47, 56, 67 và 83 GPa. Chúng tôi đọc được 24 GPa ở điểm 0, với hai đầu là 22 và 26.

| $B$, GPa | $n$ | năng lượng với $n$ | năng lượng với $\ell$ |
| --: | --: | --: | --: |
| 22 | 7,2 | −742 | −756 |
| 24 | 7,8 | −750 | −763 |
| 26 | 8,3 | −758 | −769 |

- *Hai hàng* khớp nhau trong khoảng 3 %. Đó là một dấu hiệu tốt, vì hai cách đo gần như không có gì chung.
- *Chỗ bắt đầu.* Các tác giả cho một độ nén ở áp suất không, ứng với 23,7 GPa. Họ dùng nhiều số liệu hơn và một công thức, còn chúng ta dùng bút chì.
- *Năng lượng gần như không để ý.* Hai đầu của khoảng chênh nhau 18 % ở $B$ mà chỉ 2 % ở năng lượng. Biết sơ về lực đẩy là đủ, vì lực đẩy là một phần nhỏ.

| Bạn thấy | Có thể là do |
| -------------------------- | ------------------------------------------------- |
| $B$ ra gần 28 | bạn lấy cột đầu tiên mà không lùi về số không |
| $n$ gần 70 | nhầm đơn vị: 1 GPa · 1 cm³ là 1 kJ |
| áp suất theo phần bị mất là một đường thẳng | thang của hình bạn vẽ quá nhỏ |

Bài này không cho thấy điều gì? Rằng lực đẩy là một luỹ thừa hay một hàm mũ. Cả hai dạng đều lấy một con số từ phép nén, và cả hai cho một năng lượng không lệch xa. Muốn phân biệt hai dạng thì cần cả đường cong, lên đến áp suất cao.

## Thay đổi một điều {#sec:hld-squeeze-change}

Ở 4,2 K, môđun nén khối của muối là 26,6 GPa và khoảng cách ngắn nhất là 279,8 pm [@doll1997]. Trước khi tính, hãy đoán: $n$ lớn lên hay nhỏ đi? Rồi dùng thể tích 26,38 cm³/mol và phần hút 867,8 kJ/mol.
