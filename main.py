class ConfigParser:
    def __init__(self, filename):
        self.filename = filename
        self.config = {}

    def read_config(self):
        with open(self.filename, 'r') as file:
            lines = file.readlines()
            section = None
            for line in lines:
                line = line.strip()
                if line.startswith('[') and line.endswith(']'):
                    section = line[1:-1]
                    self.config[section] = {}
                elif section and '=' in line:
                    key, value = line.split('=', 1)
                    key = key.strip()
                    value = value.strip()
                    self.config[section][key] = value

    def get_section(self, section):
        return self.config.get(section)

    def get_option(self, section, option):
        section_config = self.config.get(section)
        if section_config:
            return section_config.get(option)

    def write_config(self):
        with open(self.filename, 'w') as file:
            for section, options in self.config.items():
                file.write(f'[{section}]\n')
                for key, value in options.items():
                    file.write(f'{key} = {value}\n')
                file.write('\n')

    def add_section(self, section):
        if section not in self.config:
            self.config[section] = {}

    def add_option(self, section, option, value):
        if section in self.config:
            self.config[section][option] = value

    def remove_section(self, section):
        if section in self.config:
            del self.config[section]

    def remove_option(self, section, option):
        if section in self.config and option in self.config[section]:
            del self.config[section][option]

config = ConfigParser('example.ini')
config.read_config()
print(config.get_section('Section1'))
print(config.get_option('Section1', 'option1'))
config.add_section('Section3')
config.add_option('Section3', 'option3', 'value3')
config.write_config()
config.remove_section('Section2')
config.remove_option('Section1', 'option2')