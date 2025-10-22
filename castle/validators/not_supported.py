from castle.exceptions import InvalidParametersError


class ValidatorsNotSupported(object):

    @staticmethod
    def call(options, *args):
        """TODO: Implement this function"""
        raise InvalidParametersError("Validators are not supported")
