---
title: Hai mươi tấm ảnh của một tấm thẻ xám
source: content/A3-instrumental-analysis/02-noise/06-twenty-pictures.md
source_hash: cf1f95e5
translator: agent:vi-2026-12
reviewed_by: ""
---

Định luật căn bậc hai có đúng trong bếp nhà bạn không? Chiếc điện thoại của bạn trả lời được. Một tấm thẻ xám không bóng không hề thay đổi trong mười phút. Nếu các tấm ảnh chụp nó khác nhau thì chỗ khác ấy là nhiễu, hoặc là sự trôi, hoặc cả hai.

**Hãy viết ra một dự đoán.** Bạn chụp hai mươi tấm ảnh của cùng một tấm thẻ và đọc một ô vuông nhỏ trong mỗi tấm. Các số đọc phân tán. Bây giờ bạn lấy trung bình của bốn số đầu, của bốn số tiếp theo, và cứ thế. Năm trung bình ấy nằm sát nhau hơn mấy lần: hai lần, bốn lần, hay chưa đến hai lần?

:::: lab lab:noi-twenty-pictures (Trung bình của bốn tấm ảnh phân tán bao nhiêu?) {kind=home kit=kitchen adult=true materials="paper 2 pieces"}

::: safety {}

**Chưa có người nào làm thử.** Chúng tôi lập kế hoạch cho bài này trên giấy và tính trước điều sẽ thu được. Nếu bạn làm, bạn là người đầu tiên, và có thể có bước không diễn ra đúng như đã viết.

- **Gọi cho ai:** số cấp cứu và trung tâm chống độc của nước bạn. Ở Việt Nam, hãy gọi 115, và nếu không gọi được thì gọi 113. Từ năm 2026, ba số 113, 114 và 115 đang được gộp dần thành một số 113. Ghi cả hai số vào đây trước khi bắt đầu: ______ và ______. Việc cần làm viết ở @sec:a3-first-aid.
- **Có hai người, và một người là người lớn.** Không trẻ nào dưới sáu tuổi và không con vật nào ở trong phòng cho đến khi mọi thứ đã được cất. Trẻ em chỉ cắt giấy khi có người lớn ở bên cạnh.
- **Mặt trời:** chọn một cửa sổ không có nắng chiếu thẳng vào và không nhìn thấy mặt trời. Máy ảnh hướng vào trong phòng, quay lưng lại cửa sổ. Không ai nhìn về phía mặt trời, và không hướng máy ảnh vào mặt trời (@sec:a3-light).
- **Cửa sổ** luôn đóng. Không ai trèo lên thứ gì hay tựa vào kính. Tấm thẻ và điện thoại đứng trên cùng một cái bàn.
- **Điện thoại** chạy bằng pin, không cắm dây. Nó đứng trên một thứ vững không thể đổ.
- **Giấy dễ cháy:** không để ngọn nến, lò sưởi hay bóng đèn nóng ở gần tấm thẻ.
- **Kính bảo hộ:** ở đây không ai cần đến, vì không có gì bắn ra và không có gì bay.
- **Vứt bỏ và dọn dẹp:** cất kéo về chỗ trước tiên, rồi đến sách và điện thoại. Tấm thẻ và giấy vụn bỏ vào thùng rác hoặc để chung với giấy cũ. Các tấm ảnh thì bạn giữ lại hoặc xoá đi. Không bước nào yêu cầu bạn gửi chúng cho ai.

:::

**Bạn cần.** Một điện thoại có máy ảnh hẹn giờ được. Một miếng bìa xám không bóng, chẳng hạn bìa sau của một tập giấy viết, cỡ một tấm bưu thiếp. Một dải giấy trắng không bóng. Kéo, một ít băng dính, vài cuốn sách. Một cái đồng hồ. Một cửa sổ có ánh sáng ban ngày. Một chương trình miễn phí cho biết giá trị trung bình của một ô vuông trong ảnh. Có hai chương trình không cần tài khoản: ImageJ, với lệnh tên là Measure [@imagej2026], và GIMP, với cửa sổ biểu đồ tần số (histogram) có ghi trung bình. Bài này mất khoảng một giờ.

::: figure fig:noi-lab-card {fig=a3-02-lab-grey-card width=1}

Bên trái: cái bàn nhìn từ trên xuống. Ánh sáng đến từ bên cạnh, và máy ảnh quay lưng lại cửa sổ. Bên phải: điều điện thoại thấy, với ba ô vuông mà bạn sẽ đọc.

:::

1. **Dựng tấm thẻ.** Dán dải giấy trắng cạnh tấm thẻ xám. Dựng cả hai đứng tựa vào sách, sao cho ánh sáng từ cửa sổ chiếu lên chúng từ bên cạnh.
2. **Dựng điện thoại.** Nó đứng trên một chồng sách khác, cách nửa mét, để thấy cả hai thứ. Không phóng to, không đèn chớp, không bộ lọc, không chế độ ban đêm. Khoá nét và khoá độ sáng nếu điện thoại của bạn làm được (@sec:a3-phone).
3. **Chụp một tấm và xem các giá trị.** Dải trắng phải ở dưới 250. Nếu cao hơn, hãy làm ảnh tối đi rồi khoá lại ở đó.
4. **Chụp hai mươi tấm,** cứ nửa phút một tấm. Dùng chế độ hẹn giờ, để không ngón tay nào đẩy điện thoại. Không chạm vào thứ gì khác. Cả hai người đứng yên tại chỗ, vì một người mặc áo sáng màu cũng là một cái đèn.
5. **Chọn hai ô vuông trên tấm thẻ.** Chúng có chung điểm giữa: một ô nhỏ khoảng 10 nhân 10 điểm và một ô lớn khoảng 300 nhân 300 điểm. Chương trình cho bạn biết cỡ của ô. Chọn ô thứ ba trên dải trắng, cũng lớn.
6. **Đọc cả ba ô trong từng tấm của hai mươi tấm ảnh.** Lần nào cũng lấy đúng những chỗ ấy. Ghi các giá trị theo thứ tự thời gian.
7. **Bốc thăm.** Viết các số từ 1 đến 20 lên những mẩu giấy, trộn đều rồi xếp thành năm nhóm, mỗi nhóm bốn mẩu.

::::

## Tính toán {#sec:noi-lab-work}

**Bản ghi trước đã.** Vẽ ô nhỏ theo thời gian vào @fig:noi-lab-graph. Bạn thấy lông tơ, thấy sóng, hay thấy một đường đi về một phía? Rồi vẽ ô lớn vào cùng đồ thị ấy.

::: figure fig:noi-lab-graph {fig=a3-02-lab-twenty-means width=1}

Bản ghi của bạn vẽ vào đây. Các điểm mờ là một buổi chiều mô phỏng với một ô nhỏ, và trung bình của chúng được đặt bằng 0.

:::

**Rồi đến độ phân tán.** Với ô nhỏ, hãy tính độ lệch chuẩn bốn lần:

1. của hai mươi số đọc đơn lẻ;
2. của năm trung bình, mỗi trung bình lấy từ bốn số cạnh nhau theo thời gian;
3. của năm trung bình của các nhóm đã bốc thăm;
4. của hai mươi hiệu giữa ô nhỏ và ô lớn trong cùng một tấm ảnh.

Làm lại ba phép tính đầu cho ô lớn.

**Rồi đến tỉ số.** Đưa từng giá trị qua đường cong của điện thoại bạn trong Chương 1, hoặc qua quy tắc của chương ấy. Bạn được các phần ánh sáng. Chia phần ánh sáng của tấm thẻ cho phần ánh sáng của dải trắng, rồi tính độ phân tán của hai mươi tỉ số.

## So sánh {#sec:noi-lab-compare}

Đây là điều sẽ thu được nếu trong mười phút ấy ánh sáng ban ngày giảm 8 phần trăm, độ phơi sáng của điện thoại nhảy 1,5 phần trăm từ tấm này sang tấm khác, và ô nhỏ còn run thêm 1,5 đơn vị. **Đây là những con số tính ra, lấy giá trị giữa của 3000 buổi chiều mô phỏng. Chưa có ai đo chúng.**

| Đại lượng | Tấm thẻ, ô nhỏ | Tấm thẻ, ô lớn |
| --- | ---: | ---: |
| Giá trị trung bình | 121 | 121 |
| Độ phân tán của các số đọc đơn lẻ | 2,2 | 1,7 |
| Trung bình của bốn số theo thứ tự thời gian | 1,7 | 1,6 |
| Trung bình của bốn số bốc thăm | 1,1 | 0,8 |
| Ô nhỏ trừ ô lớn | 1,5 | |

*Khi bốc thăm, định luật đúng.* Độ phân tán giảm từ 2,2 xuống 1,1, tức là $\sqrt{4} = 2$ lần. Việc bốc thăm đã phá vỡ thứ tự, nên các số đọc trong một nhóm không biết gì về nhau.

*Theo thứ tự thời gian thì không.* Bốn số cạnh nhau có chung ánh sáng của hai phút ấy. Nếu ánh sáng đi về một phía thì chúng cùng đi, và trung bình của chúng cũng đi theo. Trong ô lớn, độ run mịn đã mất, và gần như chỉ còn lại đoạn đường đi về một phía. Ở đó các trung bình cũng tệ như các số đọc đơn lẻ.

*Bạn thu được một hình khác ư?* Vậy thì hình của bạn mới là đáng kể. Có thể trời sáng đều, và trung bình của các số cạnh nhau cũng tốt như trung bình bốc thăm. Có thể điện thoại của bạn tự chỉnh độ sáng. Hãy nhìn vào bản ghi, và nó sẽ cho bạn biết.

*Tỉ số là tốt nhất.* Ánh sáng chiếu lên tấm thẻ và lên dải trắng như nhau. Trong mô phỏng của chúng tôi, tỉ số của hai phần ánh sáng là 32,3 phần trăm, và nó phân tán 0,1. Đó là một phần 300, chỉ với một chiếc điện thoại. Dải trắng đã lấy đi cả mây *lẫn* những cú nhảy của độ phơi sáng, vì cả hai ô đều có chúng. Đó là chùm sáng thứ hai của @sec:noi-two-beams, với giá của một dải giấy.

*Hiệu của hai ô* chỉ giữ lại độ run của ô nhỏ. Ánh sáng và độ phơi sáng ở cả hai ô như nhau, nên chúng mất đi.

*Bốn con số của bạn chắc đến đâu?* Không chắc lắm. Bản thân một độ lệch chuẩn tính từ năm trung bình đã có độ không đảm bảo khoảng 35 phần trăm (@eq:sca-s-of-s). Vì thế, thu được 0,8 trong khi định luật nói 1,1 không phải là mâu thuẫn. Nếu muốn kiểm tra định luật chứ không chỉ nhìn thấy nó, bạn cần nhiều nhóm hơn.

*Đó có phải là nhiễu hạt không?* Có lẽ chỉ một phần thôi. Trước khi điện thoại lưu một tấm ảnh, một chương trình đã làm trơn và nén nó. Vì thế các điểm trong ô nhỏ của bạn biết nhau, và bạn không đếm được photon bằng cách này. Điều bài thực hành cho thấy là việc *đo lặp* làm được gì.

## Thay đổi một điều {#sec:noi-lab-change}

- Cỡ của ô nhỏ: rộng 10, 20, 40 và 80 điểm. Nếu các điểm không biết gì về nhau thì mỗi lần độ phân tán phải giảm bao nhiêu? Hãy đoán trước. Rồi tìm xem từ cỡ nào trở đi, ô lớn hơn không còn đem lại gì thêm.
- Giờ trong ngày: chụp mười tấm vào giữa trưa và mười tấm lúc chập tối, rồi nhìn ô nhỏ. Ánh sáng nào lấm tấm hơn? Quy tắc về mặt trời trong khung an toàn cũng áp dụng vào giữa trưa. Nếu nắng đã chiếu tới cửa sổ, hãy chọn cửa sổ khác.
- Dải trắng: che nó bằng một tấm thẻ xám thứ hai, rồi tính tỉ số của xám trên xám. Nó có vững hơn không?

Hãy viết bên dưới các con số của bạn: **những số này là của chiếc điện thoại này, ở chế độ này, trong ngày này.**
