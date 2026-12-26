---
title: Acid của năm 1970
source: content/P7-electrochemistry/01-can-water-carry-a-current/06-the-acid-of-1970.md
source_hash: 7340e40d
translator: agent:vi-2026-12
reviewed_by: ""
---

**Một bài thực hành trên giấy.** Bạn cần bảng dưới đây, một máy tính bỏ túi và giấy kẻ ô, hoặc một bảng tính. Một chương trình đã lấy các con số ra khỏi bản báo cáo và thử chúng với phương trình in trong đó. Chưa có người nào so chúng với bản giấy.

## Câu hỏi

Được phép tin đường thẳng của căn bậc hai đến nồng độ nào? Một định luật mà không ghi chỗ kết thúc thì chỉ là nửa định luật. Ở đây bạn tự tìm ra chỗ kết thúc, và bạn quyết định "tin" nghĩa là gì.

::: lab lab:mob-hcl-of-1970 (Đường thẳng kết thúc ở đâu?) {kind=data data=hamer-dewane-1970}

Đây là chín hàng của hydrochloric acid ở 25 °C [@hamer1970, page 24]. Bản báo cáo lấy chúng từ một đường cong trơn vẽ qua số đo của nhiều phòng thí nghiệm.

| $c$, mol/L | $\Lambda$, $10^{-4}$ S m²/mol |
| --- | --- |
| 0,0001 | 424,5 |
| 0,0005 | 422,6 |
| 0,001 | 421,2 |
| 0,005 | 415,7 |
| 0,01 | 411,9 |
| 0,05 | 398,9 |
| 0,1 | 391,1 |
| 0,5 | 360,7 |
| 1,0 | 332,2 |

**Việc của bạn.**

1. Lập một cột mới với $\sqrt{c}$.
2. Vẽ $\Lambda$ theo $\sqrt{c}$. Hãy chừa chỗ ở mép trái.
3. Kẻ một đường thẳng qua ba điểm đầu, bằng thước hoặc bằng phương pháp bình phương nhỏ nhất. Ghi lại độ cao của nó ở $c = 0$ và độ dốc.
4. Với mỗi hàng, tính xem đường thẳng nói gì, rồi trừ đi giá trị trong bảng. Ghi các hiệu vào một cột.
5. Quyết định hiệu lớn đến đâu thì bạn còn chấp nhận. Nêu lí do cho con số của mình, và đánh dấu hàng cuối cùng còn đạt.
6. Làm lại bước 3 với cả chín điểm. Độ cao ở $c = 0$ xê dịch bao nhiêu?

:::

Hãy tự làm trước đã. @fig:mob-data-residuals-1970 và những dòng tiếp theo có kết quả của chúng tôi.

## So sánh

Đường thẳng qua ba điểm của chúng tôi là $\Lambda = 426{,}0 - 152{,}7\sqrt{c}$, với $\Lambda$ theo $10^{-4}$ S m²/mol và $c$ theo mol/L. Bảng sau có các hiệu.

| $c$, mol/L | đường thẳng nói | bảng nói | hiệu |
| --- | --- | --- | --- |
| 0,005 | 415,2 | 415,7 | −0,5 |
| 0,01 | 410,8 | 411,9 | −1,1 |
| 0,05 | 391,9 | 398,9 | −7,0 |
| 0,1 | 377,7 | 391,1 | −13,4 |
| 0,5 | 318,1 | 360,7 | −42,6 |
| 1,0 | 273,3 | 332,2 | −58,9 |

::: figure fig:mob-data-residuals-1970 {fig=p7-01-data-residuals-1970 width=1}
Giá trị theo đường thẳng của ba điểm đầu, trừ đi giá trị trong bảng. Dải xám rộng nửa phần trăm của $\Lambda$. Các điểm rời khỏi dải giữa 0,01 và 0,05 mol/L. Số liệu từ Bảng 11 của [@hamer1970], một công trình của chính phủ Hoa Kỳ.
:::

**Chỗ kết thúc ở đâu?** Nếu lấy nửa phần trăm làm ranh giới thì 0,01 mol/L đạt, còn 0,05 thì không. Nếu lấy một phần mười phần trăm thì chỗ kết thúc đến trước 0,005. Câu trả lời nào cũng đúng cho mục đích của nó. Nếu bạn muốn tìm $\Lambda^\circ$, hãy nghiêm khắc. Nếu bạn muốn biết một con sông bẩn dẫn điện thế nào, hãy rộng lượng.

**Lí thuyết nói thêm gì?** Lí thuyết của Lars Onsager về đám mây ion nói rằng độ dốc của acid này phải là 158,6, và bản báo cáo dùng số ấy [@hamer1970, Table 12]. Ba điểm của chúng tôi cho 152,7. Vậy ngay cả ba điểm ấy cũng đã ở quá định luật thuần tuý một chút. Chương 3 có lí do của dấu căn.

**Các hiệu đều cùng một dấu.** Sai số của phép đo thì phải nhảy lên nhảy xuống. Ở đây chúng đi về một phía và lớn dần, nên chúng không phải là sai số. Đường thẳng đã bỏ sót một điều gì đó. Ở nồng độ cao hơn, các ion ít làm phiền nhau hơn so với điều dấu căn nói.

**Cả chín điểm.** Đường thẳng thành $422{,}7 - 90{,}7\sqrt{c}$. Độ cao của nó sai 3,3, dù điểm nào cũng được góp tiếng nói. Các điểm ở xa vừa đông vừa to tiếng. Vậy hãy chọn khoảng dùng được của định luật trước khi bạn khớp nó.

## Thay đổi một điều

- Vẽ $\Lambda$ theo $c$ chứ không theo $\sqrt{c}$. Thử tìm $\Lambda^\circ$ bằng thước. Điều gì không ổn?
- Giả sử giá trị đầu là 424,6 chứ không phải 424,5. Độ cao ở $c = 0$ của bạn xê dịch bao nhiêu? Điều này cho bạn biết chữ số cuối của dung dịch loãng nhất đáng giá bao nhiêu.
- Bảng trong bản báo cáo đi tiếp đến 6,5 mol/L. Tệp trong thư mục của cuốn sách này có đủ mọi hàng. Hãy tìm nồng độ mà ở đó $\kappa$ lớn nhất.
