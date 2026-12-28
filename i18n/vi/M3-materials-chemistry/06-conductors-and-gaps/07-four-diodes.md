---
title: Bốn điốt và một cây thước
source: content/M3-materials-chemistry/06-conductors-and-gaps/07-four-diodes.md
source_hash: 07a5dd83
translator: agent:vi-2026-12
reviewed_by: ""
---
**Bài thực hành trên giấy.** Bạn cần bút chì, giấy kẻ ô, thước và máy tính bỏ túi. Không cần chiếc đèn nào. Nếu lớp bạn đã tự đo vài chiếc đèn như ở @lab:box-three-leds, hãy thêm chúng vào bảng.

## Câu hỏi {#sec:jnc-diodes-question}

Màu cho một con số về vùng cấm, và điện áp cho một con số khác. Hai con số ấy có khớp nhau, sai không quá 0,3 eV, ở cả bốn chiếc đèn không? Và bốn điện áp biết gì về hằng số Planck? Tôi dự đoán ______.

::: lab lab:jnc-four-diodes (Bốn điốt) {kind=data data=M3/diode-colours}

**Các con số từ đâu ra.** Năm 2014, Maria Rute André và Paulo André viết một bài dạy, trong đó các lớp học đo những chiếc đèn có vỏ trong và không màu [@andre2014]. Trang của họ ghi các giá trị điển hình. Cả lớp tăng điện áp theo từng bước 0,05 V và ghi lại dòng điện. Rồi lớp vẽ phần thẳng của đồ thị và kéo nó lùi về chỗ dòng điện bằng 0. Điện áp ở chỗ ấy là điện áp ghi trong bảng.

| Màu | Bước sóng / nm | Điện áp lúc bắt đầu sáng / V |
| --- | ---: | ---: |
| đỏ | 623 | 1,78 |
| cam | 586 | 1,90 |
| lục | 567 | 2,00 |
| xanh lam | 467 | 2,45 |

**Việc của bạn.**

1. **Photon.** Với mỗi chiếc đèn, hãy tính năng lượng của photon, $E_\mathrm{ph} = 1239{,}84/\lambda$.
2. **So sánh.** Lấy số vôn trừ đi năng lượng của photon. Hai cách tìm vùng cấm có khớp nhau, sai không quá 0,3 eV không?
3. *Vẽ* điện áp (lên phía trên) theo năng lượng của photon (về bên phải). Cho các trục bắt đầu ở 1,6, nếu không thì bốn điểm của bạn sẽ dồn vào một góc.
4. **Nét thẳng.** Đặt thước qua các điểm bằng mắt. Lấy hai chỗ trên *nét thẳng*, xa nhau, và tính độ dốc.
5. **Khoảng lệch.** Nét thẳng của bạn nằm thấp hơn nét "số vôn bằng số electronvôn" bao nhiêu?
6. **Hằng số Planck, hai lần.** Lần đầu từ riêng từng chiếc đèn: $h = eU\lambda/c$. Lần sau từ độ dốc: nhân nó với $6{,}626 \times 10^{-34}$ J s.
7. **Nghi ngờ.** Nâng điện áp của đèn xanh lam lên 0,05 V, một bước của máy đo. Vẽ lại nét thẳng. Độ dốc thay đổi bao nhiêu?
:::

## So sánh {#sec:jnc-diodes-compare}

*Bước 1 và 2.*

| Màu | Năng lượng của photon / eV | Số vôn trừ số electronvôn |
| --- | ---: | ---: |
| đỏ | 1,990 | −0,21 |
| cam | 2,116 | −0,22 |
| lục | 2,187 | −0,19 |
| xanh lam | 2,655 | −0,20 |

Cả bốn đều khớp, sai không quá 0,3 eV. Cả bốn đều quá thấp, và đó không phải là tình cờ. Nếu là sai số ngẫu nhiên thì phải có vài số quá cao.

*Bước 4 và 5.* Đường thẳng khớp nhất có độ dốc 1,007 và nằm thấp hơn 0,20 V. Với một cây thước, độ dốc từ 0,95 đến 1,07 là làm tốt rồi.

*Bước 6.* Từ riêng từng chiếc đèn, bạn được 5,93; 5,95; 6,06 và $6{,}11 \times 10^{-34}$ J s. Chúng quá thấp, từ 8 đến 11 phần trăm, vì khoảng lệch nằm trong mỗi điện áp. Độ dốc cho $6{,}67 \times 10^{-34}$ J s, và nó chỉ lớn hơn 0,7 phần trăm. Độ dốc nhìn vào các *hiệu*, và ở đó khoảng lệch mất đi.

*Bước 7.* Độ dốc tăng từ 1,007 lên 1,089, tức là 8 phần trăm. Một bước nhỏ ở một chiếc đèn đã làm được thế.

## Những gì các con số này không làm được {#sec:jnc-diodes-limits}

Vậy con số 0,7 phần trăm là do may mắn. Trang ấy ghi các giá trị điển hình mà không ghi chúng tản ra bao nhiêu. Với những bước 0,05 V thì kết quả trung thực là "sai không quá khoảng một phần mười". Đèn xanh lam đứng một mình ở đầu bên phải, và nó giữ cả đường thẳng. Một chiếc đèn nằm giữa lục và xanh lam sẽ giúp được nhiều hơn hẳn một chiếc thứ tư ở gần đỏ.

Bước sóng là chỗ giữa của một cái bướu rộng chừng 25 nm, không phải một vạch sắc. Và khoảng lệch 0,2 V thuộc về *quy tắc này* cho lúc bắt đầu sáng. Nếu lớp bạn ghi điện áp mà ở đó mắt thấy ánh sáng đầu tiên trong một căn phòng tối thì khoảng lệch của lớp sẽ khác. Độ dốc thì vẫn phải gần 1.

Một lời cho những ai muốn đo. Bài thực hành ở nhà trong tập kia có đủ các quy tắc. Không ai nhìn gần vào một chiếc đèn sáng hay một chiếc đèn tử ngoại, và không ai mở chiếc đèn nào ra.
