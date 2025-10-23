import spreadsheet_column_splitter

# input_file is the file that has the original data to be split. Must be a .csv, .xls, .xlsx, or .xlsm file
input_file = "2018_Central_Park_Squirrel_Census_-_Squirrel_Data_20251016.xlsx"

# output_folder is the folder where you want the output files to be saved
output_folder = "squirrels_by_color_output"

# splitter_column is the name of the column that has the values on which to split the file
splitter_column = "Primary Fur Color"

# this is the name of the file in which to save the data (*optional). Must be .xls or .xlsx file
template_name = "squirrel_template.xlsx"

# this suffix will be appended to the output file names
naming_suffix = "squirrel_color"

###########################################

if __name__ == "__main__":
    spreadsheet_column_splitter.splitter(
        input_file=input_file,
        output_folder=output_folder,
        splitter_column=splitter_column,
        naming_suffix=naming_suffix,
        template_name=template_name
    )