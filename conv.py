import json

def convert_ruby_to_json(input_file, output_file):

    with open(input_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    content = content.replace('=>', ':')
    content = content.replace(':id', '"id"')
    content = content.replace(':title', '"title"')
    content = content.replace(':author', '"author"')
    content = content.replace(':genre', '"genre"')
    content = content.replace(':publisher', '"publisher"')
    content = content.replace(':year', '"year"')
    content = content.replace(':price', '"price"')
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(content)
    with open(output_file, 'r', encoding='utf-8') as f:
        data = json.load(f)
    return data

if __name__ == "__main__":
    convert_ruby_to_json("task1_d.json", "task1_d_convertnul.json")