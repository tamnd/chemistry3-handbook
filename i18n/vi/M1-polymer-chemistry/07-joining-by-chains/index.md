---
title: Nối dây chuyền
source: content/M1-polymer-chemistry/07-joining-by-chains/index.md
source_hash: f34c5bb1
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:rdc-opening {fig=m1-07-opening-two-flasks width=1}
Hai bình, mỗi bình có 1800 đơn vị. Ở cả hai bình, cứ một trăm liên kết nối thì một đã hình thành. Bên trái, các liên kết nối nằm rải khắp nơi và tạo thành từng đôi. Bên phải, cả 18 liên kết nối nằm trong một mạch. Do một chương trình vẽ.
:::

Đây là hai cái bình. Mỗi bình đựng một monomer, và ở mỗi bình, một phần trăm công việc đã xong. Bạn được nhìn từng phân tử một.

Trong bình thứ nhất bạn thấy các monomer, và đây đó một đôi. Đó là cách nối từng bước của Chương 4. Ai cũng nối được với ai, nên các mẩu lớn lên chậm, tất cả cùng một lúc, và không mẩu nào dài trước khi gần hết các liên kết nối đã hình thành.

Trong bình thứ hai bạn thấy các monomer, và giữa chúng là một mạch. Đó không phải là một mẩu ngắn sẽ còn lớn thêm. Nó đã xong. Giữa một đơn vị và cả một mạch, không có gì ở khoảng giữa. Một giờ sau trở lại, bạn thấy thêm những mạch cùng loại, và vẫn là một biển monomer (@fig:rdc-opening).

Bình thứ hai đựng một thứ như styrene (stiren), chất lỏng dùng để làm ra polystyrene (polistiren). (Styrene dễ bắt cháy. Nó gây kích ứng da, mắt và đường hô hấp, và hít phải nó trong thời gian dài thì hại cho cơ thể [@pubchem2026]. Chúng ta chỉ tính toán với nó.) Hãy lấy styrene nguyên chất ở 60 °C, trong đó có vài gốc tự do. Ở một gốc tự do, các phân tử nối vào lần lượt, một nghìn phân tử trong *một phần ba giây*. Vậy mà sau một giờ, chưa đến một phần trăm chất lỏng đã biến đổi.

Làm sao mạch lớn nhanh đến thế mà chất lỏng lại biến đổi chậm đến thế?

::: figure fig:rdc-three-views {fig=m1-07-three-views-polystyrene width=1}
Polystyrene theo ba cách nhìn: một chiếc cốc trong suốt, một đoạn mạch cứ hai nguyên tử carbon lại có một vòng, và công thức ngắn với dấu ngoặc. Hình vẽ.
:::

Có thể bạn đã đoán ra câu trả lời: chắc hẳn có rất ít gốc tự do. Chương này đếm chúng. Muốn đếm, ta cần ba hằng số của một bài báo năm 2024 và một ý của Tập P4, trạng thái dừng. Từ đó ta có số mạch đang sống, thời gian sống của một mạch, và độ dài của nó. Ba con số này giải thích gần hết phần còn lại: vì sao nhiều chất khơi mào hơn thì mạch lại *ngắn* hơn, vì sao hơi nóng cũng làm như vậy, vì sao một vết của một chất không đúng có thể làm cả một nồi phản ứng đứng yên, và vì sao người ta lại cố ý cho vào một vết của một chất khác.

Một quy tắc đi cùng chúng ta, như trong cả tập này. **Hãy hỏi có bao nhiêu mạch, và cái gì làm một mạch bắt đầu, cái gì làm nó kết thúc.**

Một lời cuối trước khi bắt đầu. Một khối lớn monomer khi nối lại thì toả nhiệt, và nhiệt làm nó nối nhanh hơn. Nếu nhiệt không thoát ra được thì không gì ghìm nó lại nữa. Năm 2006, một bình phản ứng trong một nhà máy nhỏ đã vượt khỏi tầm kiểm soát như thế, và một công nhân thiệt mạng [@csb2007] (@sec:bat-twelve-percent). Phản ứng này thuộc về những nhà máy được xây để làm nguội và để xả áp. Chương 8 có các con số về nhiệt. Ở đây chỉ có cơ chế và phép tính, và không trang nào của chương này là một bản hướng dẫn.

## Mục tiêu

Sau chương này bạn có thể:

- vẽ bốn bước của sự polymer hoá dây chuyền bằng mũi tên nửa đầu;
- từ ba hằng số tốc độ, tính xem có bao nhiêu mạch đang sống, một mạch sống bao lâu, và nó dài đến đâu;
- nói nhiều chất khơi mào hơn và nhiều hơi nóng hơn làm gì với tốc độ và với độ dài;
- nói điều gì xảy ra khi electron chuyển sang một phân tử khác;
- nhìn đồ thị của độ dài theo độ chuyển hoá mà nói được các mạch đã lớn lên theo cách nào.

## Bạn đã sẵn sàng chưa?

1. Mũi tên nửa đầu có nghĩa gì, và [[radical|gốc tự do]] là gì? (@sec:arr-hook và @def:rad-radical, cả hai ở Tập O1.)
2. Một bồn tắm có vòi và lỗ thoát. Nước chảy vào 5 L/phút, và trong bồn lúc nào cũng có 20 L. Một giọt nước ở lại bao lâu? (@sec:nev-stock ở Tập P4.)
3. Một [[chain-reaction|phản ứng dây chuyền]] quay 200 vòng cho mỗi lần khởi đầu. Điều gì xảy ra với nó nếu bạn lấy mất một hạt mang? (@def:whl-chain-length.)

Các câu trả lời là: một electron chuyển chỗ, và một gốc tự do có một electron không có bạn; 4 phút; khoảng 100 vòng không bao giờ xảy ra, vì một lần khởi đầu cho hai hạt mang.

Nếu câu 2 là dễ thì bạn đã có dụng cụ cho cả chương. Lượng tồn là dòng nhân với thời gian ở lại. Các mạch đang sống là một lượng tồn như thế.

## Dự đoán

Có người cho vào bình lượng chất khơi mào gấp bốn. Điều gì xảy ra với tốc độ, và điều gì xảy ra với độ dài trung bình của các mạch?

Hãy chọn cho mỗi thứ: gấp bốn, gấp đôi, như cũ, một nửa, một phần tư. Viết ra lựa chọn của bạn và một lí do. Chúng ta sẽ trở lại với nó ở @sec:rdc-four-times.
