% Convert JPL Horizons Kepler ephemeris into EXOSIMS-ready .mat file

inputFile = 'horizons_resultsKep.txt';  % horizons output
outputFile = 'KepOrbitNew.mat';         % EXOSIMS-ready file


% Read Horizons file
file = fopen(inputFile, 'r');

jd_tdb = [];
state = [];

inData = false;

while ~feof(file)

    line = strtrim(fgetl(file));

    % start of ephemeris
    if contains(line, '$$SOE')
        inData = true;
        continue;
    end

    % end of ephemeris
    if contains(line, '$$EOE')
        break;
    end

    if ~inData || isempty(line)
        continue;
    end

    % separate horizons columns
    fields = strsplit(line, ',');

    if numel(fields) < 8
        continue;
    end

    % convert jd to number
    jd = str2double(strtrim(fields{1}));

    % convert pos, vel to number
    values = str2double(fields(3:8));

    % check row values are finite numbers
    if isfinite(jd) && all(isfinite(values))

        % append data to build trajectory
        jd_tdb(end+1,1) = jd;
        state(end+1,:) = values;

    end

end

fclose(file);


% Check trajectory

if isempty(jd_tdb)
    error('No valid ephemeris data found.');
end

if size(state,2) ~= 6
    error('State array must have six columns.');
end

if any(diff(jd_tdb) <= 0)
    error('Time vector must be increasing.');
end


fprintf('Number of ephemeris points: %d\n', length(jd_tdb));

fprintf('First JD: %.6f\n', jd_tdb(1));
fprintf('Last JD:   %.6f\n', jd_tdb(end));

disp('First state:')
disp(state(1,:))
disp('Last state:')
disp(state(end,:))


% Save EXOSIMS-ready file

save(outputFile, 'jd_tdb', 'state');

fprintf('\nSaved EXOSIMS trajectory: %s\n', outputFile);