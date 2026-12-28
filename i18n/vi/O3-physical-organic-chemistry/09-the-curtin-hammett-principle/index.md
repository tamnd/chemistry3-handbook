---
title: Nguyên lí Curtin-Hammett
source: content/O3-physical-organic-chemistry/09-the-curtin-hammett-principle/index.md
source_hash: d7da4bc7
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:cuh-opening-two-rooms {fig=o3-09-opening-two-rooms width=1}
Một cánh cửa rộng, hai căn phòng, hai lối ra. Phòng bên trái đầy người, phòng bên phải gần như trống. Phần lớn mọi người ra về bằng lối nào?
:::

Một ngôi nhà có hai phòng. Gần như tất cả khách đứng ở phòng bên trái, chỉ vài người đứng ở phòng bên phải. Giữa hai phòng là một cánh cửa rộng mở, và mọi người thong thả đi qua đi lại suốt buổi. Mỗi phòng có một lối ra. Lối ra của phòng đầy là một cái cổng hẹp với một người gác chậm chạp. Lối ra của phòng trống là một cầu trượt (@fig:cuh-opening-two-rooms). Đến nửa đêm, bạn đếm những người đã ra ngoài. Nhiều người ra qua cổng hơn, hay qua cầu trượt hơn?

Chỉ đếm đầu người trong phòng thì bạn không nói được. Một vị khách trượt xuống cầu trượt để lại một chỗ trống ở phòng bên phải, và ngay lập tức có người khác từ bên trái đi sang. Thế nên căn phòng trống có thể đưa phần lớn đám đông ra ngoài mà cả buổi tối trông vẫn trống.

Các phân tử cũng làm như thế. Hãy nghĩ đến một phân tử có hai hình dạng, A và B. Nó ở hình dạng A trong 99,5 % thời gian. Mỗi hình dạng có sản phẩm riêng. Cuối cùng, 95 % sản phẩm đến từ hình dạng B. Đây là các con số của một mô hình, nhưng những trường hợp như vậy là có thật, và một trường hợp đã làm cả một ngành ngạc nhiên (@sec:cuh-wrong-crystal). Ai thắng, số đông hay người nhanh?

::: figure fig:cuh-three-views-two-shapes {fig=o3-09-three-views-two-shapes width=1}
Hai hình dạng, nhìn theo ba cách: bạn thấy gì, các phân tử làm gì, và các kí hiệu nói gì. Mô hình.
:::

@fig:cuh-three-views-two-shapes cho thấy chính điều ấy trong một cái bình. Bạn thấy một chất lỏng trong suốt. Các phân tử trong đó đổi hình dạng không ngừng. Bên phải là một đường có hai ngọn đèo, và một mũi tên nằm giữa hai đỉnh. Chính một mũi tên ấy quyết định sản phẩm nào thắng, miễn là các hình dạng đổi qua lại nhanh hơn nhiều so với lúc chúng phản ứng. Quy tắc này là **nguyên lí Curtin-Hammett**. Chương này kể vì sao nó đúng, và khi nào nó không đúng.

## Mục tiêu

Học xong chương này, bạn có thể:

- tính tỉ số của hai sản phẩm từ độ cao của hai ngọn đèo, và làm ngược lại;
- nói bằng một câu cho mỗi trường hợp: khi nào phần của các hình dạng có vai trò, và khi nào không;
- phân biệt cửa nhanh, cửa chậm và trường hợp ở giữa;
- nêu một thí nghiệm cho thấy cánh cửa nhanh đến đâu;
- giải thích vì sao một chất xúc tác có thể làm việc qua một dạng mà hầu như không ai nhìn thấy;
- chặn lại một kết luận sai rút ra từ một phổ hoặc từ một tinh thể.

## Bạn đã sẵn sàng chưa?

1. Hai hình dạng chênh nhau 5,7 kJ/mol. Ở 25 °C, phần của mỗi hình dạng là bao nhiêu?
2. Hai sản phẩm tạo thành song song, và không sản phẩm nào quay trở lại. Điều gì quyết định tỉ số của chúng: độ sâu của hai thung lũng hay độ cao của hai ngọn đèo?
3. Một giai đoạn có hằng số 0,10 mỗi giây. Chu kì bán huỷ của nó dài bao lâu?

Đáp án là đây. Ở câu 1, trọng số của hình dạng nằm cao hơn là $\mathrm{e}^{-5{,}7/2{,}479} = 0{,}10$. Vậy các phần là 1/1,10 và 0,10/1,10, tức là 91 % và 9 % (@eq:trn-share). Ở câu 2, đó là độ cao của hai ngọn đèo. Ở câu 3, nó là $0{,}693/0{,}10 = 6{,}9$ giây. Nếu bạn đúng hai trong ba câu, hãy đi tiếp. Nếu không, hãy đọc khung dưới đây trước.

> **Kiểm soát động học.** Khi các sản phẩm không thể quay trở lại, con đường nhanh hơn làm ra nhiều sản phẩm của nó hơn. Khi ấy hỗn hợp cho bạn biết về các ngọn đèo, chứ không phải về các thung lũng của sản phẩm (@def:cjg-kinetic-control). Trong chương này, không sản phẩm nào quay trở lại.

> **Từ độ cao đến hằng số.** Phương trình Eyring biến năng lượng Gibbs hoạt hoá thành hằng số tốc độ (@def:pas-gibbs-energy-of-activation). Thừa số $kT/h$ như nhau cho mọi giai đoạn ở cùng một nhiệt độ. Vì thế *tỉ số* của hai hằng số chỉ cần *hiệu* của hai độ cao.

Ở 25 °C, năng lượng $RT$ là $\qty{2.479}{kJ/mol}$. Trang nào chúng ta cũng dùng con số này.

## Dự đoán

Hãy trở lại ngôi nhà. Một vị khách kéo cánh cửa rộng gần khép lại, để mọi người phải đi qua từng người một. Cái cổng và cầu trượt vẫn như cũ. Lối ra nào được lợi? Hãy viết câu trả lời cùng một lí do. Rồi viết xem số người đếm được ở ngoài phải thế nào thì bạn chịu bỏ câu trả lời ấy. @sec:cuh-between có lời giải.
