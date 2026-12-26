---
title: Phương trình Nernst
source: content/P7-electrochemistry/05-the-nernst-equation/index.md
source_hash: 9152d4bb
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:nst-opening-eleven {fig=p7-05-opening-eleven width=1}
Một trang của một bài báo năm 1954, với một dải giấy che bảy trong tám hàng. Các số là điện áp của một loại pin, tính bằng vôn. Số liệu: Bates và Bower [@bates1954].
:::

Trang giấy trong @fig:nst-opening-eleven có 88 điện áp của một cái pin. Một bên của pin là hydrogen, bên kia là silver chloride. Cả hai đứng trong cùng một dung dịch hydrochloric acid. Mỗi hàng ứng với một độ đặc của acid, mỗi cột ứng với một nhiệt độ từ 0 đến 90 °C. Chúng tôi đặt một dải giấy lên trang này. Chỉ còn hở hàng trên cùng, hàng của acid loãng nhất. Bảy mươi bảy số nằm dưới dải giấy. Vài số trong đó bạn đã gặp ở Tập P2.

Trong chương này, bạn sẽ tự viết ra bảy mươi bảy số ấy. Bạn được cho hàng trên cùng, và không được cho phép đo nào khác trên pin. Bạn được dùng một định luật, đám mây ion của Chương 3, và những gì người ta biết về nước tinh khiết. Rồi chúng ta cất dải giấy đi. Trong các số của bạn, 76 số lệch bài báo không quá một milivôn. Số cuối cùng trượt 1,005 milivôn.

Hàng trên cùng không thể biết có gì dưới dải giấy. Vậy phần còn lại phải nằm trong định luật và trong nước. Làm sao một dòng ngắn lại chứa được nhiều đến thế?

Bạn đã biết dòng ấy. Tập P2 gọi nó là phương trình Nernst (@law:ele-nernst), và ở đó nó đến từ năng lượng Gibbs của cả một phản ứng. Lối đi ấy ngắn, nhưng nó che mất một điều. Vôn kế không biết năng lượng Gibbs là gì. Ở mặt kim loại chỉ có những ion đáp xuống và những ion rời đi, ngoài ra không có gì nữa. Vì thế chúng ta bắt đầu lại, từ một ranh giới.

## Mục tiêu

Sau chương này bạn có thể:

- suy ra định luật Nernst từ một điện cực đang nghỉ;
- nói vì sao cùng một số 59 milivôn trở lại ở mọi phần của môn học, và nó tăng thế nào theo nhiệt độ;
- dự đoán điện áp của một cái pin, đúng đến một milivôn, trước khi có ai lắp nó;
- rút thế điện cực chuẩn và hệ số hoạt độ ra khỏi những điện áp đo được, và nói chúng chắc chắn đến đâu;
- đổi hai thế điện cực thành độ tan của một muối;
- phân biệt thế điện cực chuẩn với thế điều kiện.

## Bạn đã sẵn sàng chưa?

1. Một ion bạc đi từ một dung dịch có điện thế 0 vào một kim loại có điện thế 0,50 V. Phần điện của nó tăng bao nhiêu, tính bằng kJ/mol? Xem @def:sit-electrochemical-potential.
2. Một hạt có thể đi qua một ranh giới. Khi nó nghỉ, đại lượng nào bằng nhau ở hai phía? Xem @law:sit-equal-at-rest.
3. Theo định luật có cỡ ion 0,50 nm, $\ln\gamma_\pm$ của hydrochloric acid ở 0,01 mol/kg bằng bao nhiêu? Xem @law:com-with-size.
4. Một cái pin có $E^\circ = \qty{0.460}{V}$ và hai electron. Điện áp của nó bằng bao nhiêu khi $Q_\mathrm{r}$ là 100? Xem @eq:ele-nernst.

Câu trả lời là: (1) 48 kJ/mol. (2) Thế điện hoá của hạt này. (3) $-1{,}175\times0{,}1/(1 + 0{,}164) = -0{,}101$. (4) 0,401 V.

## Dự đoán

Cái pin của @fig:nst-opening-eleven đứng ở 25 °C với acid 0,1 mol/kg, và đồng hồ chỉ 0,352 V. Bạn thay acid bằng một dung dịch loãng hơn mười lần. Đồng hồ chỉ bao nhiêu?

- **A.** Khoảng 0,29 V. Ít ion hơn thì pin yếu hơn.
- **B.** Khoảng 0,35 V. Hai bên có cùng một acid, nên nó triệt tiêu.
- **C.** Khoảng 0,41 V. Một hệ số mười đáng giá 59 mV.
- **D.** Khoảng 0,46 V.

Hãy viết ra chữ bạn chọn và một lí do. @sec:nst-two-borders sẽ trở lại câu này.
